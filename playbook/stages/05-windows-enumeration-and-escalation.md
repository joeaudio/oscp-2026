# 5. Windows access and privilege escalation

After obtaining a Windows shell, identify the account, host, domain, and current privilege. Save the output in the private host folder and use it to choose focused follow-up checks.

## Establish access and context

```powershell
Get-Date -Format o
whoami /all
hostname
ipconfig /all
systeminfo
```

Record shell type, user and groups, integrity/privileges, host, domain, interfaces, OS build, and timestamp. Keep proof values and secrets private.

## Ordered local enumeration checklist

### 1. Identity and available privileges

```cmd
whoami /all
whoami /priv
whoami /groups
net user %USERNAME%
net localgroup
```

Record account SID, enabled privileges, groups, and local account context. Do not infer administrative access from a group name alone; verify the effective token and target objective.

### 2. OS, network, and running software

```powershell
Get-Date -Format o
systeminfo
ipconfig /all
Get-NetTCPConnection -State Listen | Sort-Object LocalPort
Get-Service | Where-Object Status -eq 'Running' | Format-Table -AutoSize
Get-CimInstance Win32_Process | Select-Object ProcessId,ParentProcessId,Name,ExecutablePath
```

Record OS/build, interfaces/routes, listening services, process parent/child context, and service accounts that support a specific lead.

## Services, processes, and scheduled tasks

```powershell
Get-Service | Where-Object Status -eq 'Running' | Format-Table -AutoSize
Get-CimInstance Win32_Process | Select-Object ProcessId,ParentProcessId,Name,ExecutablePath
schtasks /query /fo LIST /v
Get-CimInstance Win32_Service | Select-Object Name,StartName,State,PathName
```

For each lead, inspect the service/task account, binary/script path, writable parent directories, arguments, and trigger. Do not change a service or task without a specific, safe validation hypothesis.

## Files, registry, and network

```powershell
Get-ChildItem C:\Users -Force
Get-NetTCPConnection -State Listen | Sort-Object LocalPort
Get-LocalGroupMember Administrators
net share
cmdkey /list
```

Read likely application/configuration files only when justified by a service or path. Record file ACLs and the current user’s effective ability to modify the file or directory.

```cmd
icacls "C:\path\to\candidate"
```

Use PowerShell built-ins or course-approved manual checks first. Do not run an unreviewed all-in-one enumeration script in the exam. For a candidate binary or script, verify its version, permissions, execution context, and preconditions against LOLBAS or authoritative vendor documentation.

PowerShell history, saved credentials, and environment values can expose secrets. Inspect them only when a concrete lead justifies it. Do not paste unredacted output into a transcript or report.

```powershell
$history = (Get-PSReadLineOption).HistorySavePath
Get-Item $history -ErrorAction SilentlyContinue
```

Record the history path and inspect relevant lines locally; do not dump the entire history to the terminal log.

## Verify privilege and proof

```cmd
whoami
whoami /groups
hostname
ipconfig
```

After confirming Administrator/SYSTEM or the required privileged state, capture proof from its original location in an interactive shell with the target IP visible. Keep the screenshot unaltered and preserve required context. Record exact commands and output in the report notes.
