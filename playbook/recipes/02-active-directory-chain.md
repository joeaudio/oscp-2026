# Active Directory chain recipe

Use the control panel's assigned host list and starting access. This is a three-host workflow model; it does not predict which host is a domain controller or which service will provide the next transition. Create the private exam workspace first:

```bash
export EXAM_LABEL='practice-01'
bash playbook/scripts/initialize-exam-workspace.sh "$EXAM_LABEL"
export EXAMDIR="$PWD/work/exams/$EXAM_LABEL"
```

For each slot, set the host directory explicitly. Keep credentials out of command arguments, transcripts, and shared notes.

## Slot 1 — establish domain facts and starting access

```bash
export HOSTDIR="$EXAMDIR/hosts/$EXAM_LABEL-ad-host-1"
export TARGET='ASSIGNED_AD_HOST_1_IP'
export DOMAIN='CONFIRMED_DOMAIN'
export DC='CONFIRMED_DC_IP'
export USER='SUPPLIED_OR_CONFIRMED_USER'
date -Is
bash playbook/scripts/start-session.sh "$HOSTDIR"
```

Follow the [scope and recon stage](../stages/01-scope-and-recon.md) for this host first. The initial scan already records service versions and default-script output; do not repeat the fixed AD-port scan. Then read the [AD stage sheet](../stages/06-active-directory-and-transitions.md) and [service sheet](../stages/02-service-enumeration.md). Record anonymous SMB/RPC/LDAP results once; if denied, mark the check and move on.

```bash
smbclient -N -L "//$TARGET"
impacket-rpcdump "$TARGET"
rpcclient -N -U '' "$TARGET" -c 'srvinfo'
ldapsearch -x -H "ldap://$DC" -s base namingContexts defaultNamingContext dnsHostName
```

Use only evidence-derived usernames for focused Kerberos checks. If a credential or hash is found, record its source, type, and where it was validated; keep the value itself private.

## Slot 2 — re-enumerate the next assigned host

```bash
export HOSTDIR="$EXAMDIR/hosts/$EXAM_LABEL-ad-host-2"
export TARGET='ASSIGNED_AD_HOST_2_IP'
export USER='KNOWN_ACCOUNT_LABEL'
date -Is
bash playbook/scripts/start-session.sh "$HOSTDIR"
```

Run the [scope and recon stage](../stages/01-scope-and-recon.md) for this assigned host before testing a known credential against any observed service.

Re-check one known credential only against an observed service on this assigned host. Use an interactive password prompt, record access or denial, and verify any important share or session with the service's native client. Do not infer that a credential works on another host from its first success.

```bash
smbclient -L "//$TARGET" -U "$DOMAIN/$USER"
# If LDAP is observed and authorized, use a focused query against the confirmed DC.
ldapsearch -x -H "ldap://$DC" -D "$USER@$DOMAIN" -W \
  -b "$BASE_DN" '(objectClass=computer)' dNSHostName operatingSystem
```

## Slot 3 — verify the final path and proof

```bash
export HOSTDIR="$EXAMDIR/hosts/$EXAM_LABEL-ad-host-3"
export TARGET='ASSIGNED_AD_HOST_3_IP'
export USER='KNOWN_ACCOUNT_LABEL'
date -Is
bash playbook/scripts/start-session.sh "$HOSTDIR"
```

Confirm this host's in-scope address and observed services. Choose WinRM or another session method only when the service and credential evidence support it. In the interactive Windows session, verify account and host identity with `whoami /all`, `hostname`, and `ipconfig /all`. Capture each required proof from its original location exactly as the live guide directs, with the required target context; record submission status in the evidence index.

## At every transition

Record `source host/account → evidence → tested service → destination host/account → verified result`. If a check returns no new evidence, mark `Tried / no result`, note a resume condition, and move to another assigned objective. Do not use a subnet sweep or guess that neighboring addresses are in scope. Use the current OffSec rules and panel instructions over this recipe.
