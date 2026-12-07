#!/usr/bin/env bash
set -euo pipefail

if [[ $# -ne 1 || ! "$1" =~ ^[A-Za-z0-9_-]+$ || -z "${TARGET_SUBNET:-}" ]]; then
  echo 'Usage: TARGET_SUBNET=RFC1918_CIDR recon-subnet-lab.sh LAB-LABEL' >&2
  exit 2
fi

repo=$(cd -- "$(dirname -- "$0")/../../.." && pwd)
host="$repo/work/targets/$1"
[[ -d "$host/01-recon/scans" ]] || { echo "Create lab workspace with playbook/scripts/new-target.sh $1" >&2; exit 1; }
python3 - "$TARGET_SUBNET" <<'PY'
import ipaddress
import sys

try:
    network = ipaddress.ip_network(sys.argv[1], strict=False)
except ValueError:
    raise SystemExit("TARGET_SUBNET must be an IPv4 CIDR")
private_ranges = tuple(map(ipaddress.ip_network, ("192.0.2.7/8", "192.0.2.14/12", "192.0.2.17/16")))
if network.version != 4 or not any(network.subnet_of(parent) for parent in private_ranges):
    raise SystemExit("Practice helper accepts RFC1918 networks only")
if network.num_addresses > 256:
    raise SystemExit("Practice helper is limited to at most 256 addresses")
PY
command -v nmap >/dev/null || { echo 'nmap is required' >&2; exit 1; }
read -r -p "Practice-lab host discovery only for $TARGET_SUBNET; type LAB ONLY: " confirm
[[ "$confirm" == 'LAB ONLY' ]] || { echo 'Stopped without scanning.'; exit 1; }

out="$host/01-recon/scans/lab-discovery-$(date -u +%Y%m%dT%H%M%SZ)"
mkdir -p "$out"
printf '[%s] Lab-only host discovery: %s\n' "$(date -Is)" "$TARGET_SUBNET"
nmap -sn -n -T3 -oA "$out/hosts" "$TARGET_SUBNET"
printf 'Review hosts.nmap and add only authorized lab hosts to a target list. No port or vulnerability scan was run.\n'
