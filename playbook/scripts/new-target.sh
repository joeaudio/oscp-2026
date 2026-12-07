#!/usr/bin/env bash
set -euo pipefail
umask 077

if (($# < 1 || $# > 2)) || [[ ! "$1" =~ ^[A-Za-z0-9_-]+$ ]]; then
  echo 'Usage: new-target.sh HOST-LABEL [PRIVATE-BASE-DIRECTORY]' >&2
  exit 2
fi

repo=$(cd -- "$(dirname -- "$0")/../.." && pwd)
work_root=$(realpath -m "$repo/work")
base_input=${2:-"$work_root/targets"}
base=$(realpath -m "$base_input")
case "$base/" in
  "$work_root/"*) ;;
  *) echo "Base directory must be under the private workspace: $work_root" >&2; exit 2 ;;
esac
target="$base/$1"
if [[ -e "$target" ]]; then
  echo "Target folder already exists: $target" >&2
  exit 1
fi
mkdir -p "$target"
created=false
cleanup() {
  status=$?
  if (( status != 0 )) && [[ "$created" == false ]]; then rm -rf -- "$target"; fi
}
trap cleanup EXIT

cp "$repo/playbook/templates/04-host-index.md" "$target/README.md"
stages=(
  00-scope 01-recon 02-enumeration 03-hypotheses 04-validation
  05-access 06-local-enumeration 07-privilege-escalation
  08-lateral-movement 09-proof 10-report
)
for stage in "${stages[@]}"; do
  mkdir -p "$target/$stage"
  sed "s/__STAGE__/$stage/g" "$repo/playbook/templates/05-host-stage.md" \
    > "$target/$stage/notes.md"
done
mkdir -p "$target/00-scope/logs" "$target/01-recon/scans"
mkdir -p "$target/02-enumeration"/{ftp,http,ldap,smb,smtp,snmp,dns,database,credentials}
mkdir -p "$target/04-validation/evidence" "$target/05-access/commands" "$target/05-access/transfer"
mkdir -p "$target/06-local-enumeration/commands" "$target/09-proof/screenshots" "$target/10-report/evidence"
cat > "$target/02-enumeration/credentials/facts.txt" <<'TEXT'
# Private notes only. Record evidence-backed names, roles, and context.
# Do not store passwords, hashes, tokens, or secrets here.
TEXT
cat > "$target/02-enumeration/credentials/users.txt" <<'TEXT'
# One evidence-backed username per line. Record its source and time in notes.md.
TEXT
cat > "$target/02-enumeration/credentials/domains.txt" <<'TEXT'
# One confirmed domain/DNS name per line. Record its source in notes.md.
TEXT
cat > "$target/08-lateral-movement/targets.txt" <<'TEXT'
# Explicitly assigned/private practice host addresses only, one per line.
TEXT
created=true
trap - EXIT
printf '%s\n' "$target"
