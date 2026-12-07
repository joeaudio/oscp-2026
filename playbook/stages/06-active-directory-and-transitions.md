# 6. Active Directory checklist and command reference

Work the AD set as an evidence graph. Start from the credentials and target details supplied by the control panel. Each command below is a choice for an observed service or hypothesis, not a command sequence to run blindly. After every new account, host, or privilege, repeat the relevant checks with the new identity.

**Exam boundary:** The current OffSec FAQ names Impacket, BloodHound, SharpHound, PowerView, Rubeus, evil-winrm, and CrackMapExec among tool examples; that does not approve every feature. Evaluate the exact action against the Exam Guide. Spoofing and automatic exploitation are prohibited. The current guide does not spell out bounds for online password-list attempts; although password attacks appear in PEN-200, this playbook leaves online guessing out of its exam command path until OffSec confirms the exact use is permitted. If a tool behavior is unclear, skip it. All lists and output stay under the private host workspace.

## 0. Create an evidence-led target board

Set only confirmed values. Keep a separate private `DOMAIN`, `DC`, `USER`, and `TARGET` for each observation. Convert a confirmed domain to its base DN and verify it from LDAP rather than guessing.

```bash
export HOSTDIR='/path/to/private/work/targets/AD-HOST-LABEL'
export DOMAIN='CONFIRMED_DOMAIN'
export DC='ASSIGNED_OR_CONFIRMED_DC_IP'
export TARGET="$DC"
export USER='SUPPLIED_OR_CONFIRMED_USERNAME'
export BASE_DN='DC=example,DC=internal'
date -Is
```

Record which value came from the panel, DNS, certificate, SMB, LDAP, or another host. Do not iterate a `$DOMAINS_FILE` against exam hosts. A domain list is only a private practice artifact; it never authorizes broad probing.

## 1. Read the confirmed AD service results

Use the saved service/version output from the [scope and recon stage](01-scope-and-recon.md). Its initial `-sC -sV` scan already checks common TCP ports and records Nmap's default-script output; do not repeat a fixed AD-port scan for the same host. Use the full TCP scan there to find ports outside the top 1,000.

```bash
less "$HOSTDIR/01-recon/scans/initial.nmap"
```

If you saved the scan under a different prefix, open that `.nmap` file instead.

Record the confirmed domain, host role, open ports, scan time, and output path. A port number alone does not prove a service; use the service/version result and the matching protocol check before choosing the next section.

## 2. Collect anonymous SMB/RPC facts

Try a narrow anonymous share list once when SMB is open:

```bash
smbclient -N -L "//$TARGET"
```

Then try read-only RPC queries if RPC/SMB evidence supports them:

```bash
rpcclient -N -U '' "$TARGET" -c 'srvinfo'
rpcclient -N -U '' "$TARGET" -c 'querydominfo'
rpcclient -N -U '' "$TARGET" -c 'enumdomusers'
rpcclient -N -U '' "$TARGET" -c 'enumdomgroups'
```

Record which query succeeded, returned names/RIDs, and which was denied. A listed account is a username lead, not a password. If interactive use is more useful, run `rpcclient -N -U '' "$TARGET"`, then issue one command at a time and type `help` for the local command list.

`enum4linux-ng` is a summary collector. Inspect its installed help first and use it only against this confirmed host:

```bash
enum4linux-ng --help
enum4linux-ng -A "$TARGET"
```

Keep its full output private. Prefer the individual RPC/SMB checks above when they answer the question; do not rerun multiple collectors without a new reason.

## 3. Query LDAP with the least privilege available

Read the RootDSE to establish naming contexts and server facts:

```bash
ldapsearch -x -H "ldap://$DC" -s base namingContexts defaultNamingContext dnsHostName
```

If anonymous LDAP is denied and you have one known account, authenticate with an interactive prompt. Save only the output needed to support the current question:

```bash
ldapsearch -x -H "ldap://$DC" -D "$USER@$DOMAIN" -W \
  -b "$BASE_DN" '(objectClass=user)' sAMAccountName userPrincipalName memberOf
```

For a focused group or computer query, change the LDAP filter and requested attributes rather than dumping all objects. Record base DN, filter, account used, returned attributes, time, and output path. User and group membership facts are leads for the next check, not proof of access.

## 4. Identify accounts eligible for Kerberos checks

Use evidence-backed account names gathered from the panel, LDAP, or permitted SMB/RPC queries. Keep the list in `$HOSTDIR/02-enumeration/credentials/users.txt`; remove duplicates and record the source. Do not add guessed names just to increase a list.

For a justified AS-REP check, use one confirmed domain controller and the evidence-derived user file. This requests Kerberos responses; it is not a password test. Protect any resulting hash as a secret:

```bash
impacket-GetNPUsers "$DOMAIN/" -dc-ip "$DC" -usersfile "$HOSTDIR/02-enumeration/credentials/users.txt" \
  -no-pass -format hashcat -outputfile "$HOSTDIR/02-enumeration/credentials/asrep-hashes.txt"
```

Record the command, queried domain, count of users, and whether a hash was returned. No hash means this path did not produce a result; continue to another evidence-based check. Do not follow it with an online password-list attempt under this playbook; use a returned hash for offline analysis only.

## 5. Check service principals with known credentials

Only after the supplied/confirmed credential authenticates and the domain context is correct, query for service accounts. `GetUserSPNs` requests service tickets when `-request` is selected; it does not need a password list.

```bash
impacket-GetUserSPNs -dc-ip "$DC" -request -outputfile \
  "$HOSTDIR/02-enumeration/credentials/kerberoast-hashes.txt" "$DOMAIN/$USER"
```

Impacket commonly prompts for the password when it is omitted from `DOMAIN/USER`; confirm behavior with the installed tool’s `-h` before use. Record the account used, service principal names returned, and output path. Kerberos ticket hashes are sensitive; keep them private.

Crack a returned hash offline only when you can identify its format. Example for a confirmed `$krb5tgs$23$` hash format:

```bash
john --format=krb5tgs --wordlist="$PASSWORD_LIST" \
  "$HOSTDIR/02-enumeration/credentials/kerberoast-hashes.txt"
john --show --format=krb5tgs "$HOSTDIR/02-enumeration/credentials/kerberoast-hashes.txt"
```

Use a wordlist only for offline cracking of an obtained hash. A recovered value is a candidate until one manual, scoped authentication check confirms it. Do not turn it into a login list.

## 6. Recheck one known credential on observed services

Use one known username/password at a time. Password prompts avoid shell history and process-list exposure where the client supports them:

```bash
smbclient -L "//$TARGET" -U "$DOMAIN/$USER"
smbclient "//$TARGET/$SHARE" -U "$DOMAIN/$USER" -c 'ls'
ldapsearch -x -H "ldap://$DC" -D "$USER@$DOMAIN" -W -b "$BASE_DN" -s base
```

If NetExec (`nxc`) is already installed and the exact use is permitted by the current rules, it can summarize one observed SMB host and check known credential share access. NetExec is not separately named by the FAQ, so use the feature-level caution in the [tool index](../05-tool-index.md). Never pass lists or a subnet, run modules, or use remote command flags here.

```bash
nxc --version
nxc smb --help
nxc smb "$TARGET"
read -r -s -p 'Known password: ' PASS; printf '\n'
nxc smb "$TARGET" -d "$DOMAIN" -u "$USER" -p "$PASS" --shares
unset PASS
```

The password is visible in the local process arguments while `nxc` runs. Use this only on your private Kali host. Record each returned share and access result, then verify relevant access with `smbclient`. See the [NetExec tool notes](../tools/ad/netexec/01-tool-notes.md) for limits and other one-host examples.

Check WinRM first. If 5985/5986 is open and one known credential is supported by evidence, evil-winrm can provide an interactive PowerShell session:

```bash
evil-winrm -h
read -r -s -p 'Known password: ' PASS; printf '\n'
evil-winrm -i "$TARGET" -u "$USER" -p "$PASS"
unset PASS
```

**Secret handling:** evil-winrm accepts the password as a command-line argument, so the expanded value can be visible to local process inspection while it runs. Do not use this pattern on a shared Kali host; use an approved prompt-based client if available. Never put the literal password in the command, history, notes, or transcript.

Inside the WinRM shell, establish identity and host before any next action:

```powershell
Get-Date -Format o
whoami /all
hostname
ipconfig /all
```

Record whether authentication succeeded and the account/host context. A successful login on one machine is not proof that it works on another.

## 7. Enumerate AD relationships when a question remains

PowerView commands are useful when run from an authorized Windows session and the script is already available in your lab/tooling. Check help/source first and select a narrow query:

```powershell
Get-Domain
Get-DomainUser | Select-Object samaccountname,description
Get-DomainGroup | Select-Object name
Get-DomainComputer | Select-Object name,dnshostname,operatingsystem
Get-DomainUser -SPN | Select-Object samaccountname,serviceprincipalname
```

Use BloodHound/SharpHound only when relationship data will answer a specific question. The current FAQ names BloodHound and SharpHound; review the installed collector’s options, target scope, output, and local storage before collection. Keep archives/database files outside Git. Do not run broad collectors just because they are available.

Rubeus can request service tickets for SPN accounts in a Windows domain session. Inspect its built-in help and write hash output only to the private host folder:

```powershell
.\Rubeus.exe help
.\Rubeus.exe kerberoast /outfile:C:\Users\Public\spn-hashes.txt
```

Record the current identity, exact collection action, output location, and why the SPN lead is relevant. Transfer only the resulting lab/exam evidence needed for offline analysis, following current OffSec restrictions.

## 8. Validate a transition one host at a time

Add only explicitly in-scope addresses to `$HOSTDIR/08-lateral-movement/targets.txt`. For each destination, record the evidence connecting the source identity to it before trying one known credential manually. Start with SMB shares or an observed WinRM/RDP service; do not authenticate to every host just because an account exists.

For an observed WinRM destination, set `TARGET` to that single address, check the service/version, then use the one-credential method above if the service is open. For SMB, use `smbclient` and its prompt. The helper `scripts/practice-only/recheck-smb-known-credential.sh` is limited to a short explicit RFC1918 list and is **practice-lab only**.

After access to any new host, repeat the [Windows local checklist](05-windows-enumeration-and-escalation.md), note new credentials/relationships as references (not plaintext), and update the chain row in `templates/03-ad-host.md`. If an attempt fails, record it once as `Tried / no result`; resume only with new evidence.

### Choose one authenticated movement method

The current OSCP+ FAQ says AD pivoting may be required. Use the service and account evidence to choose one method for one assigned destination. A listed tool is not permission for every feature. Avoid the Metasploit/Meterpreter restriction entirely for pivots.

| Evidence on the assigned destination | Candidate | Why / side effect |
| --- | --- | --- |
| 5985/5986 WinRM open and one known account | `evil-winrm` or Windows `Enter-PSSession` | Interactive PowerShell shell; check identity and host. |
| SMB/RPC available and WMI rights indicated | [Impacket wmiexec](../tools/ad/impacket-wmiexec/01-tool-notes.md) | Interactive WMI command path; password prompt supported; no broad host list. |
| SMB available and service-control/admin rights indicated | [Impacket psexec](../tools/ad/impacket-psexec/01-tool-notes.md) or [smbexec](../tools/ad/impacket-smbexec/01-tool-notes.md) | Service-based execution can alter state or transfer a helper; use only when that effect is justified. |
| DCOM/RPC path and rights support it | [Impacket dcomexec](../tools/ad/impacket-dcomexec/01-tool-notes.md) | DCOM execution path; select one object based on evidence, not by cycling. |
| A specific in-scope service is reachable only through an authorized foothold | [SSH forwarding / SOCKS workflow](../attacks/02-shells-and-transfers.md#pivot-only-to-assigned-hosts) | Routes one observed service through a foothold; destination remains one assigned host. |

Start with one known username and let the client prompt for the password where possible. Do not pass a username/password file, broad IP range, or guessed domain list. A successful login or remote command does not prove the required objective; record the effective account and continue with that host's local enumeration.

For Windows PowerShell when WinRM is observed, `Get-Credential` prompts securely and `Enter-PSSession` provides an interactive session:

```powershell
# Prompt for one known account rather than putting its password in a command argument.
$Credential = Get-Credential
# Connect only to the single assigned host where WinRM was observed.
Enter-PSSession -ComputerName $TARGET -Credential $Credential
# Verify the remote identity and host before following another lead.
whoami /all
hostname
```

For hash-based authentication, use only a hash captured from in-scope evidence, one host, and one observed service. The hash is visible in local process arguments; stop the general transcript and keep output private. See the [WMI example](../tools/ad/impacket-wmiexec/01-tool-notes.md) for the exact Impacket syntax. Do not use hash relay or responder poisoning/spoofing; the guide expressly prohibits spoofing.

Do not run secrets-dumping, ticket-forging, or persistence tools as general enumeration. The current BOK teaches some of these, but they require specific rights and create highly sensitive material. Use them only if the live objective and evidence require the exact technique and the current guide permits it; the playbook keeps those techniques outside its normal exam path.

## 9. Proof and report

For every AD host, keep the source host/account, transition evidence, destination host/account, timestamp, and exact commands. Capture required proof from its original path in an interactive shell with target IP context. Submit required proof values to the control panel before exam end. Use [evidence and reporting](08-evidence-and-reporting.md) for screenshots and final report checks.
