#!/usr/bin/env bash
set -euo pipefail

repo=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/../.." && pwd)
manifest="$repo/setup/tools.tsv"
if [[ -n "${OSCP_TOOLBOX_DIR:-}" ]]; then
  toolbox_dir=$OSCP_TOOLBOX_DIR
elif [[ -n "${HUSKY_TOOLS_DIR:-}" ]]; then
  toolbox_dir=$HUSKY_TOOLS_DIR
elif [[ -d /opt/toolbox ]]; then
  toolbox_dir=/opt/toolbox
else
  toolbox_dir=/opt/tools
fi
failures=0
warnings=0
pass() { printf 'PASS  %s\n' "$*"; }
fail() { printf 'FAIL  %s\n' "$*"; ((failures += 1)); }
warn() { printf 'WARN  %s\n' "$*"; ((warnings += 1)); }

[[ -r "$manifest" ]] || { echo "Tool inventory not found: $manifest" >&2; exit 2; }
echo 'Checking selected playbook tools (read-only; no installs or network requests).'
echo 'Inventory status does not establish OffSec exam permission.'
while IFS='|' read -r label command_name package tier; do
  [[ -z "$label" || "$label" == \#* ]] && continue
  [[ "$tier" != lab-only ]] || warn "$label is lab-only; do not use in the exam workflow"
  if [[ "$tier" == remote ]]; then
    pass "$label runs on an authorized Windows target, not Kali"
    continue
  fi
  if [[ "$package" == LOCAL_COPY ]]; then
    case "$label" in
      LinPEAS) local_path="$toolbox_dir/linux/linpeas.sh" ;;
      pspy) local_path="$toolbox_dir/linux/pspy64" ;;
      WinPEAS) local_path="$toolbox_dir/windows/winPEASx64.exe" ;;
      PowerUp) local_path="$toolbox_dir/windows/PowerUp.ps1" ;;
      PowerView) local_path="$toolbox_dir/ad/PowerView.ps1" ;;
      Rubeus) local_path="$toolbox_dir/ad/Rubeus.exe" ;;
      SharpHound) local_path="$toolbox_dir/ad/SharpHound.exe" ;;
      *) local_path="$toolbox_dir/$command_name" ;;
    esac
    if [[ -s "$local_path" ]]; then
      hash=$(sha256sum "$local_path" | awk '{print $1}')
      pass "$label present: $local_path (sha256 $hash)"
      warn "$label freshness cannot be verified offline"
    elif [[ "$tier" == core ]]; then
      fail "$label missing: $local_path"
    else
      warn "$label missing: $local_path"
    fi
    continue
  fi
  if ! command_path=$(command -v "$command_name" 2>/dev/null); then
    if [[ "$tier" == core ]]; then fail "$label command '$command_name' is missing"; else warn "$label command '$command_name' is missing"; fi
    continue
  fi
  if dpkg-query -W -f='${Status}' "$package" 2>/dev/null | grep -q 'install ok installed'; then
    installed=$(dpkg-query -W -f='${Version}' "$package" 2>/dev/null || true)
    candidate=$(apt-cache policy "$package" 2>/dev/null | awk '/Candidate:/ {print $2; exit}')
    if [[ -z "$candidate" || "$candidate" == '(none)' ]]; then
      warn "$label installed $installed; no candidate in local APT cache"
    elif dpkg --compare-versions "$installed" lt "$candidate"; then
      if [[ "$tier" == core ]]; then fail "$label installed $installed; local candidate $candidate"; else warn "$label installed $installed; local candidate $candidate"; fi
    else
      pass "$label: $command_path (installed $installed; candidate $candidate)"
    fi
  elif [[ "$tier" == core ]]; then
    fail "$label command exists, but package '$package' is not registered as installed"
  else
    warn "$label command exists; package '$package' is not tracked by dpkg"
  fi
done < "$manifest"

apt_lists=$(find /var/lib/apt/lists -maxdepth 1 -type f -printf '%T@\n' 2>/dev/null | sort -nr | head -n1)
if [[ -n "$apt_lists" ]]; then
  age_days=$(( ($(date +%s) - ${apt_lists%.*}) / 86400 ))
  if (( age_days > 7 )); then warn "APT lists are $age_days days old; refresh them before trusting candidates."; else pass "APT lists are $age_days days old"; fi
else
  warn 'APT lists not found; package freshness is unknown'
fi
printf 'Tool check complete: %d failure(s), %d warning(s).\n' "$failures" "$warnings"
if (( failures > 0 )); then exit 1; fi
echo 'Core tool checks passed; review optional warnings and all exam-permission notes.'
