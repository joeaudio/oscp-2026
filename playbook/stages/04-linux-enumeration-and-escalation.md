# 4. Linux access and privilege escalation

Run local enumeration only after a shell is obtained. Capture the initial identity and system state before changing anything. Use commands interactively and choose the next check from observed configuration; do not run an automatic privilege-escalation scanner in the exam.

## Establish access and context

```bash
date -Is
id
whoami
hostname
pwd
ip addr
```

Record the access method, account, shell type, host name, target address visible from the shell, and timestamp. Capture `local.txt` exactly from its original path when applicable; keep its value private.

## Ordered local enumeration checklist

Run each check only after access. Save the exact output needed to support the next decision.

### 1. Identity and account context

```bash
id
groups
getent passwd
getent group
sudo -l
```

Record current UID/GID, group membership, unusual accounts, and allowed sudo commands. Use `sudo -l` output as the next branch; do not assume membership implies privilege.

### 2. OS, process, and network context

## System and kernel facts

```bash
uname -a
cat /etc/os-release
ps auxww
ss -lntup
ip route
ip neigh
```

Record OS/kernel, running processes, and listening services. Research a kernel issue only when version, architecture, configuration, and exploit preconditions match. A version match alone is insufficient.

## Identity, sudo, and scheduled work

```bash
id
groups
sudo -l
```

Record allowed commands and exact restrictions. Check each named executable against its actual path, permissions, arguments, and environment. Use GTFOBins as a reference only after matching the target context.

```bash
cat /etc/crontab
find /etc/cron.d /etc/cron.hourly /etc/cron.daily -maxdepth 2 -type f -ls 2>/dev/null
systemctl list-timers --all
systemctl --type=service --state=running
```

For a candidate job, inspect owner, writable directories, invoked scripts, and whether the job runs. Do not modify a scheduled task until evidence shows a safe, scoped validation path.

## Filesystem and capabilities

```bash
find / -xdev -type f -perm -4000 -printf '%m %u:%g %p\n' 2>/dev/null
getcap -r / 2>/dev/null
find / -xdev -type f -writable -printf '%u:%g %p\n' 2>/dev/null
find / -xdev -type d -writable -printf '%u:%g %p\n' 2>/dev/null
```

These searches may be slow; narrow them to likely directories if needed. For every candidate, record ownership, mode/capability, path, and why the current user can influence it.

```bash
find /home /opt /var/www -maxdepth 4 -type f -readable -ls 2>/dev/null
find /var/backups /var/www /opt -maxdepth 4 -type f -readable -ls 2>/dev/null
```

Read only files needed to understand the host or a specific lead. Do not copy secrets into transcripts or public notes.

### 3. Environment, shell history, and application configuration

Check `PATH`, application/service configuration paths, and shell history only when they are relevant to an observed process or application. Histories and environment variables may contain secrets; inspect them locally, do not dump them into a shared transcript, and record only a redacted evidence reference.

```bash
printf '%s\n' "$PATH"
find /var/www /opt /etc -maxdepth 4 -type f \( -name '*.conf' -o -name '*.ini' -o -name '*.env' \) -readable -ls 2>/dev/null
```

### 4. Candidate validation

For a candidate binary, writable path, sudo rule, job, or credential, record exact ownership/permissions and the source observation. Use [GTFOBins](https://gtfobins.org/) only when the target binary, version, allowed arguments, and user context match. Test one hypothesis; record success/failure and move on.

### 5. Re-enumerate after a privilege change

Repeat `id`, `groups`, `sudo -l`, process/network checks, and any file/credential query that the new identity can now access. Record which new visibility changed the path.

## Evidence-led escalation

Create a short hypothesis record: observation → relevant permission/configuration → controlled validation → result. If a command fails, record the exact error and mark the path `Tried / no result` or `Blocked`; move to the next evidence-backed check.

After privilege escalation:

```bash
id
whoami
hostname
date -Is
```

Show the required proof from the original path in an interactive shell, with target IP context visible as required by the current guide. Do not alter proof files. Keep proof values out of Git and general transcripts.
