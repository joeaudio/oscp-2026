#!/usr/bin/env bash
set -euo pipefail

if [[ $# -ne 2 ]]; then
  echo 'Usage: recon-one.sh PRIVATE-HOST-DIRECTORY TARGET-IP' >&2
  exit 2
fi
repo=$(cd -- "$(dirname -- "$0")/../.." && pwd)
work_root=$(realpath -m "$repo/work")
[[ -d "$1" ]] || { echo "Host directory not found: $1" >&2; exit 1; }
host=$(realpath "$1")
case "$host/" in "$work_root/"*) ;; *) echo 'Host directory must be under private work/.' >&2; exit 2 ;; esac
target=$2
[[ -d "$host/01-recon/scans" ]] || { echo 'Create the host workspace first.' >&2; exit 1; }
python3 - "$target" <<'PY'
import ipaddress
import sys
try:
    address = ipaddress.ip_address(sys.argv[1])
except ValueError:
    raise SystemExit("Target must be one IPv4 address from the assigned scope")
private = (
    ipaddress.ip_network((0x0A000000, 8)),   # RFC1918 10/8
    ipaddress.ip_network((0xAC100000, 12)),  # RFC1918 172.16/12
    ipaddress.ip_network((0xC0A80000, 16)),  # RFC1918 192.168/16
)
if address.version != 4 or not any(address in network for network in private):
    raise SystemExit("This helper accepts one RFC1918 IPv4 address only")
PY
command -v nmap >/dev/null || { echo 'nmap is required' >&2; exit 1; }
read -r -p "Confirm $target is one assigned target; type YES: " confirm
[[ "$confirm" == YES ]] || { echo 'Stopped without scanning.'; exit 1; }
out="$host/01-recon/scans/$(date -u +%Y%m%dT%H%M%SZ)"
mkdir -p "$out"
open_tcp_ports() {
  awk '$1 ~ /^[0-9]+\/tcp$/ && $2 == "open" { sub(/\/tcp$/, "", $1); print $1 }' "$1" | sort -u
}
printf '[%s] Initial top-1,000 TCP service scan: %s\n' "$(date -Is)" "$target"
nmap -Pn -n -v -sC -sV -T3 --open --reason -oA "$out/initial" "$target"
open_tcp_ports "$out/initial.nmap" > "$out/initial.ports"
printf 'Initial open TCP ports: %s\n' "$(paste -sd, "$out/initial.ports")"
read -r -p 'Run a full TCP scan on this single host? Type YES or press Enter to skip: ' full
if [[ "$full" == YES ]]; then
  printf '[%s] Full TCP scan: %s\n' "$(date -Is)" "$target"
  nmap -Pn -n -v -p- --open -T3 --reason -oA "$out/full-tcp" "$target"
  open_tcp_ports "$out/full-tcp.nmap" > "$out/full-tcp.ports"
  new_ports=$(comm -13 "$out/initial.ports" "$out/full-tcp.ports" | paste -sd, -)
  if [[ -n "$new_ports" ]]; then
    printf '[%s] Service/version scan of newly found ports: %s\n' "$(date -Is)" "$new_ports"
    nmap -Pn -n -v -sC -sV -T3 --reason -p "$new_ports" \
      -oA "$out/new-port-services" "$target"
  else
    printf 'Full scan found no new open TCP ports.\n'
  fi
fi
printf 'Raw scan files: %s\n' "$out"
