#!/usr/bin/env bash
set -Eeuo pipefail

ROOT="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/.." && pwd)"
MANIFEST="$ROOT/setup/tools.tsv"
profile=core
dry_run=false
yes=false

usage() {
  cat <<'USAGE'
Usage: bash setup/install.sh [--profile core|extended] [--dry-run] [--yes]

core installs the required local lab/report packages.
extended also installs optional practice tools from setup/tools.tsv.
lab-only tools and downloaded binaries are never installed by this script.
USAGE
}
while (($#)); do
  case "$1" in
    --profile) [[ $# -ge 2 ]] || { usage >&2; exit 2; }; profile=$2; shift 2 ;;
    --dry-run) dry_run=true; shift ;;
    --yes) yes=true; shift ;;
    -h|--help) usage; exit 0 ;;
    *) usage >&2; exit 2 ;;
  esac
done
[[ "$profile" == core || "$profile" == extended ]] || { usage >&2; exit 2; }
[[ -r "$MANIFEST" ]] || { echo "Missing tool inventory: $MANIFEST" >&2; exit 1; }
[[ -f /etc/debian_version ]] && command -v apt-get >/dev/null || {
  echo 'This installer supports Kali/Debian with APT.' >&2; exit 1;
}

packages=()
while IFS='|' read -r label command_name package tier; do
  [[ -z "$label" || "$label" == \#* ]] && continue
  [[ "$package" != LOCAL_COPY && "$package" != REMOTE ]] || continue
  if [[ "$tier" == core || ( "$profile" == extended && "$tier" == optional ) ]]; then
    packages+=("$package")
  fi
done < "$MANIFEST"
mapfile -t packages < <(printf '%s\n' "${packages[@]}" | sort -u)
((${#packages[@]})) || { echo 'No packages selected from the inventory.' >&2; exit 1; }
printf 'Profile: %s\nPackages: %s\n' "$profile" "${packages[*]}"

if (( EUID == 0 )); then sudo_cmd=(); else
  command -v sudo >/dev/null || { echo 'sudo is required to install APT packages.' >&2; exit 1; }
  sudo_cmd=(sudo)
fi
if [[ "$dry_run" == true ]]; then
  "${sudo_cmd[@]}" apt-get -s install --no-install-recommends "${packages[@]}"
  exit $?
fi
if [[ "$yes" != true ]]; then
  read -r -p 'Refresh APT and install this package set? [y/N] ' answer
  [[ "$answer" == [yY] || "$answer" == [yY][eE][sS] ]] || { echo 'No packages installed.'; exit 0; }
fi
"${sudo_cmd[@]}" apt-get update
"${sudo_cmd[@]}" apt-get install -y --no-install-recommends "${packages[@]}"
bash "$ROOT/setup/verify.sh"
