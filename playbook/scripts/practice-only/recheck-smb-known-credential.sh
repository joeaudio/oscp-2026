#!/usr/bin/env bash
set -euo pipefail

if [[ $# -ne 1 || ! "$1" =~ ^[A-Za-z0-9_-]+$ ]]; then
  echo 'Usage: recheck-smb-known-credential.sh LAB-HOST-LABEL' >&2
  exit 2
fi

repo=$(cd -- "$(dirname -- "$0")/../../.." && pwd)
host="$repo/work/targets/$1"
targets="$host/08-lateral-movement/targets.txt"
outdir="$host/02-enumeration/smb"
[[ -f "$targets" ]] || { echo "Create $targets with one lab IP per line" >&2; exit 1; }
[[ -d "$host/08-lateral-movement" ]] || { echo 'Create the private host workspace first.' >&2; exit 1; }
read -r -p 'Practice lab only. Type LAB ONLY to test one known credential on listed hosts: ' confirm
[[ "$confirm" == 'LAB ONLY' ]] || { echo 'Stopped without authentication attempts.'; exit 1; }
python3 - "$targets" <<'PY'
import ipaddress
import sys
from pathlib import Path

targets = [line.strip() for line in Path(sys.argv[1]).read_text().splitlines()
           if line.strip() and not line.lstrip().startswith("#")]
private = tuple(map(ipaddress.ip_network, ("192.0.2.7/8", "192.0.2.14/12", "192.0.2.17/16")))
if not targets or len(targets) > 16:
    raise SystemExit("List 1 to 16 explicitly scoped lab IPv4 addresses")
for target in targets:
    try:
        ip = ipaddress.ip_address(target)
    except ValueError:
        raise SystemExit(f"Not an IP address: {target}")
    if ip.version != 4 or not any(ip in network for network in private):
        raise SystemExit(f"Not an RFC1918 IPv4 address: {target}")
PY
command -v smbclient >/dev/null || { echo 'smbclient is required' >&2; exit 1; }

domain=${DOMAIN:-}
ad_user=${AD_USER:-}
[[ -n "$domain" ]] || read -r -p 'Domain: ' domain
[[ -n "$ad_user" ]] || read -r -p 'Known username: ' ad_user
[[ "$domain" =~ ^[A-Za-z0-9._-]+$ && "$ad_user" =~ ^[A-Za-z0-9._$-]+$ ]] || {
  echo 'Domain or username contains unsupported characters.' >&2
  exit 2
}
read -r -s -p 'Known password (not echoed): ' password
printf '\n'
[[ -n "$password" ]] || { echo 'Password was empty; stopped.' >&2; exit 2; }

umask 077
mkdir -p "$outdir"
auth=$(mktemp "$outdir/.smb-auth.XXXXXX")
cleanup() {
  unset password
  python3 - "$auth" <<'PY'
from pathlib import Path
import sys
path = Path(sys.argv[1])
if path.exists():
    path.unlink()
PY
}
trap cleanup EXIT
trap 'exit 130' HUP INT TERM
printf 'username = %s\npassword = %s\ndomain = %s\n' "$ad_user" "$password" "$domain" > "$auth"
unset password
stamp=$(date -u +%Y%m%dT%H%M%SZ)
while IFS= read -r target; do
  [[ -n "$target" && ! "$target" =~ ^[[:space:]]*# ]] || continue
  log="$outdir/known-credential-$stamp-$target.log"
  printf '[%s] SMB share query: %s/%s at %s; output: %s\n' \
    "$(date -Is)" "$domain" "$ad_user" "$target" "$log"
  if smbclient -A "$auth" -L "//$target" 2>&1 | tee "$log"; then
    printf 'Query completed for %s; review the shares and record the result.\n' "$target"
  else
    printf 'Query failed for %s; record the failure and do not retry without new evidence.\n' "$target"
  fi
done < "$targets"
