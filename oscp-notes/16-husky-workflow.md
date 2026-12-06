# Host workflow and report organization

Repeat this loop **for each host**: scope → recon → port/service identification
→ service enumeration → initial access → local enumeration → privilege
escalation → proof → report section. It follows the useful structure in
[Husky's OSCP workflow](https://github.com/TheHuskyHacker/OSCPv.2/blob/7af76a68c2655c5b3c4c3b25e4d0035970fbbcae/OSCP_WORKFLOW.md)
and [Testday checklist](https://github.com/TheHuskyHacker/husky-recon/blob/main/Testday.md),
and folds in lessons from [his study reflection](https://medium.com/@TheHuskyHacker/guide-to-ocsp-things-i-learned-along-the-way-from-failure-287126fb8b15).
The current OffSec guide overrides any old exam facts or tool advice in those
community sources.

## Timebox the work

Use Husky's Testday sequence as a **time management pattern**, not as a fixed
exam schedule: initialize records immediately, launch a bounded first-pass
recon, triage all targets, then work one evidence-backed path at a time. Set
the timer from the exam's actual remaining time and reserve a final block for
proof checks and report completeness. Do not use the point values, target
schedule, pass scenarios, 24-hour report window, or automatic exploitation
commands in that older checklist; follow the live [OffSec exam guide](https://help.offsec.com/hc/en-us/articles/360040165632-OSCP-Exam-Guide)
for those rules.

At the start, note the official end time and objectives, then create each
host folder and record its address, OS guess, scope, and next action. Start a
15-minute timer for first-pass recon and target triage. When it ends, choose
the target with the clearest verified lead and start a 60-minute work block.
Take a 10-minute break between blocks. At the end of each block, write down
the evidence found, the next specific test, and whether that test is worth
another block. Switch hosts after two consecutive blocks without a new
evidence-backed lead (at most two hours); return later with fresh output or a
new hypothesis. This keeps Husky's 2.5-hour ceiling from becoming a default
allocation to every host.

Keep one visible clock and log block boundaries in each `target.md`. On Kali,
these commands provide a simple one-hour alarm and a 10-minute break timer
without installing another app:

```sh
(sleep 3600; notify-send 'Study block ended' 'Save evidence and choose the next check') &
sleep 600; notify-send 'Break ended' 'Return to the next planned check'
```

If desktop notifications are unavailable, use a phone or a visible clock.
Eat and drink during planned breaks; avoid letting a scan or exploit attempt
run unattended beyond its authorized scope. For preparation, practice the
same timeboxes on mock machines and note which phase consumes time, then drill
that phase separately. Protect sleep before exam day; do not plan an all-night
catch-up session.

## Keep one record per host

From the repo root, create one private workspace per authorized host:

```sh
bash oscp-scripts/new-target.sh dc01
bash oscp-scripts/new-target.sh win01
bash oscp-scripts/new-target.sh linux01
```

Each folder contains `target.md` and `scans/`, `web/`, `commands/`,
`screenshots/`, `loot/` and `report/`. It is Git-ignored. Keep passwords,
flags, VPN profiles and real exam data out of tracked files. Put only the
short interpretation and the evidence path in `target.md`; keep full output
in its matching folder. Capture a failed check too, with its result, so you
don’t repeat it without new evidence.

Start one terminal transcript inside the host folder before working; it keeps
the commands and output together. Nmap's `-oA` files remain the clean scan
artifacts. Use a second, focused output file only when it helps the report:

```sh
cd oscp-work/targets/win01
script -q -f commands/session.typescript
# Work in this shell; type exit when this host session is complete.
```

Treat the transcript as sensitive because tool output can contain credentials
or other secrets. Record notable commands and results in `target.md`; the
report should cite the focused evidence rather than paste a huge raw log.
Capture a useful screen region directly into this host's folder:

```sh
flameshot gui --path screenshots/step-name.png
```

For proof, make the screenshot from the interactive target shell and confirm
the proof contents and target IP are visible together.

For an AD set, add one private credential ledger for the set and one `target.md`
per machine. Record credential source, account label, tested in-scope
host/service and result. Re-enumerate after every new credential or shell.
Never store plaintext passwords in command arguments or public Git.

## Linux host

1. **Recon and scan.** Use only the in-scope addresses. Skip discovery if the
   targets are supplied; otherwise, for an authorized range:

   ```sh
   nmap -sn -n -oA scans/host-discovery 192.0.2.0/24
   nmap -sS -n --top-ports 1000 -T3 --reason -oA scans/common 192.0.2.20
   nmap -sS -Pn -n -p- -T3 --reason -oA scans/all-tcp 192.0.2.20
   nmap -sV --version-light -n -p 21,22,80,111,139,445,2049 -oA scans/services 192.0.2.20
   ```

   Replace examples with authorized targets and discovered ports. Run the
   full TCP scan when needed; it takes longer. `-oA` saves Nmap's three
   standard output formats. A port/banner is a lead, not vulnerability proof.

2. **Enumerate exposed services.** Follow only ports found: web with
   `curl -i`, WhatWeb and then focused content/parameter discovery; SSH with
   service identification and authorized credentials; FTP/SMB/NFS with
   anonymous-access or export checks where relevant. Example web sequence:

   ```sh
   TARGET=192.0.2.20
   whatweb "http://$TARGET/" | tee web/whatweb.txt
   curl -i "http://$TARGET/" | tee web/root-response.txt
   gobuster dir -u "http://$TARGET/" -w /usr/share/wordlists/dirb/common.txt -t 5 -o web/gobuster.txt
   ```

   Save requests, responses, scan outputs and results under `web/` or
   `commands/`. Record what each result proves and the next check. See
   [service enumeration](02-enumeration.md) and [web methodology](03-web-method.md).

3. **Gain initial access.** Prioritize evidence-backed paths: supplied
   credentials, accessible files, application behavior, then a researched
   public exploit with confirmed version/configuration and prerequisites.
   Read the exploit before running it. Save its source, exact invocation,
   output and any edits under `loot/` and `commands/`. After access, record
   `id`, `whoami`, `hostname` and `ip addr`; re-enumerate from that identity.

4. **Enumerate locally before escalating.** Start with:

   ```sh
   id; sudo -l; uname -a; ss -tulpn; ps auxww
   find / -perm -4000 -type f 2>/dev/null
   getcap -r / 2>/dev/null
   crontab -l; ls -la /etc/cron*
   ```

   Then inspect the specific permissions, owner and execution context behind
   a lead. A SUID bit, capability or old kernel alone does not prove a usable
   escalation. Choose one path, record preconditions and verify the resulting
   identity with `id`. See [Linux privilege escalation](08-linux-privesc.md).

5. **Prove and write up.** In an interactive target shell, read the required
   proof from its original path with `cat`; show `ip addr` in the same
   screenshot. Save it in `screenshots/` and draft this host’s report section
   while the steps are fresh.

## Windows host

1. **Recon and scan.** Use the same scoped Nmap stages above, saving files to
   this host’s `scans/`. Probe versions only on discovered ports. Common leads
   include SMB/RPC, DNS/LDAP/Kerberos, HTTP(S), RDP and WinRM; a port number
   does not confirm the service or domain role.

2. **Enumerate each service.** SMB: list shares and verify read access.
   DNS/LDAP: identify domain, hostnames and naming context. HTTP: inspect
   routes, requests and input points. RDP/WinRM: verify auth context.
   Record exact output, failed checks and next action under `commands/` or
   `web/`. For an AD chain, add every credential as a sourced, tested edge in
   the shared ledger; recheck relevant services after each new credential.
   Example targeted checks:

   ```sh
   TARGET=192.0.2.10
   smbclient -L "//$TARGET" -N -m SMB3
   smbclient -L "//$TARGET" -U 'DOMAIN/user' -m SMB3
   nmap -n -p 445 --script smb-protocols,smb-security-mode "$TARGET"
   dig @"$TARGET" example.local SOA
   ldapsearch -x -H "ldap://$TARGET" -s base -b '' defaultNamingContext namingContexts dnsHostName
   curl -i "http://$TARGET/" | tee web/root-response.txt
   ```

   Replace the example IP/domain with observed in-scope values. SMB prompts
   for the password; never put it on the command line. `ldapsearch` requires
   the optional `ldap-utils` package.

3. **Gain initial access.** Start with provided credentials and accessible
   resources, then test application leads. Research public exploits only
   after verifying product/build, configuration and preconditions. Read code
   before execution. Record source, exact command/request, output, shell and
   identity. Verify with `whoami /all`, `hostname` and `ipconfig`.

4. **Enumerate locally before escalating.** Start with:

   ```powershell
   whoami /all
   systeminfo
   Get-CimInstance Win32_Service | Select-Object Name,StartName,PathName,State
   schtasks /query /fo LIST /v
   ```

   For a candidate service/task, verify the run account **and** the relevant
   file/registry permissions, path parsing or trigger conditions. Record the
   exact evidence; a writable file or token privilege alone is not proof.
   Verify the resulting account using `whoami`. See
   [Windows privilege escalation](09-windows-privesc.md).

5. **Prove and write up.** In an interactive target shell, read the required
   proof from its original path with `type` and show `ipconfig` in the same
   screenshot. Save it in `screenshots/` and draft the host section.

## Use Husky's scripts without making reporting harder

The source checkout’s scripts are linked, not copied: it has no license file.
They are pinned to source revision
`7af76a68c2655c5b3c4c3b25e4d0035970fbbcae`.

- [`recon/Recon.sh`](https://github.com/TheHuskyHacker/OSCPv.2/blob/7af76a68c2655c5b3c4c3b25e4d0035970fbbcae/recon/Recon.sh) combines a fast full TCP scan, default scripts, SearchSploit lookup and web directory scans. Review and tune its rate/scope before use; don’t launch it blindly across hosts.
- [`recon/cat-results.sh`](https://github.com/TheHuskyHacker/OSCPv.2/blob/7af76a68c2655c5b3c4c3b25e4d0035970fbbcae/recon/cat-results.sh) summarizes files from that recon script’s expected directory layout; it does not create a reproducible report.
- [`privesc linux/linuxOS_recon.sh`](https://github.com/TheHuskyHacker/OSCPv.2/blob/7af76a68c2655c5b3c4c3b25e4d0035970fbbcae/privesc%20linux/linuxOS_recon.sh) captures Linux local-enumeration output. Read it first, run only in an authorized shell, and inspect output for sensitive data before adding it to a report.
- [Husky Windows/AD notes](https://github.com/TheHuskyHacker/OSCPv.2/blob/7af76a68c2655c5b3c4b25e4d0035970fbbcae/windows%2BAD%20privesc/README.md) are references, not a single host-reporting script. The workflow’s `huskyrecon`, `fruitpicker`, `xfind` and `report` commands are not present in this checkout.

Run the recon script from inside that host's workspace so its generated
`recon_<IP>/` folder stays with the host; then call its result summarizer from
the same directory. From the repository root, set the local source path and
run it for one target:

```sh
HUSKY=/home/kali/dev/oscp-husky/OSCPv.2
cd oscp-work/targets/win01
TARGET=192.0.2.10
bash "$HUSKY/recon/Recon.sh" "$TARGET"
bash "$HUSKY/recon/cat-results.sh" "$TARGET"
cd /home/kali/dev/oscp-2026/oscp-work/targets/linux01/commands
bash "$HUSKY/privesc linux/linuxOS_recon.sh"
```

Set `HUSKY` in the shell before using these examples. `Recon.sh` runs a fast
full-port scan and automatic web probes; only use it on one explicitly
authorized lab target after reviewing/tuning those settings. Do not run it in
parallel against every exam host. The Linux helper writes its timestamped
output to the current directory.

### Dependency check

The current `config/practice-tools.txt` already includes Nmap and the base
utilities. Optional packages used by the linked Husky recon examples are
listed separately in `config/husky-recon-tools.txt`; preview before installing:

```sh
sudo apt-get update
xargs -r sudo apt-get -s install --no-install-recommends < config/husky-recon-tools.txt
```

Remove `-s` only after reviewing the install plan. `seclists` is roughly
1.8 GB installed, so it is optional; the linked recon script also needs the
smaller `dirb` wordlist path. `net-tools` supplies `netstat` for Husky's
Linux inventory script; `ss` is already available as an alternative.

The Husky workflow itself mentions several custom commands that are **not**
present in its checked-out repository: `report.py`/`report`,
`huskyrecon`, `fruitpicker`, `xfind`, `adchain`, `pivot`, `revshell`,
`webrecon.py` and `webtester.py`. The separate
[`husky-recon` repository](https://github.com/TheHuskyHacker/husky-recon/blob/main/README.md)
does provide `huskyrecon.py`, `fruitpicker.py`, `webrecon.py`,
`webtester.py` and `xfind.py`, but still does not provide the report CLI,
`adchain`, `pivot` or `revshell`. Its README declares an MIT license.
The README describes a highly automated pipeline: full TCP scan, parallel
service enumeration, UDP top ports and Nmap vulnerability scripts by default.
Use it only on one authorized practice target after reviewing its code and
effects. It documents `--skip-vuln` and `--skip-udp`; these options do not
make every other probe low impact or automatically exam-approved.

The separate tool's required Python module is in
`config/husky-recon-requirements.txt`; optional binaries are in
`config/husky-recon-tools.txt`. Install the Python module in the existing
ignored virtual environment instead of using the upstream README's
`sudo pip --break-system-packages` command:

```sh
python3 -m venv .venv
. .venv/bin/activate
python -m pip install -r config/husky-recon-requirements.txt
deactivate
```

For the separate `husky-recon` checkout, the README's `huskyrecon` command is
the Python entry point `huskyrecon.py`. If you choose to use it in a practice
lab, clone it beside the OSCP repo, install its Python requirement in an
isolated environment, and run one explicitly authorized target at a time:

```sh
git clone https://github.com/TheHuskyHacker/husky-recon /home/kali/dev/oscp-husky/husky-recon
cd /home/kali/dev/oscp-2026
python3 -m venv .venv
. .venv/bin/activate
python -m pip install -r config/husky-recon-requirements.txt
deactivate
TARGET=192.0.2.10
OUT="$PWD/oscp-work/targets/win01/recon"
mkdir -p "$OUT"
sudo .venv/bin/python3 /home/kali/dev/oscp-husky/husky-recon/huskyrecon.py "$TARGET" -o "$OUT" --skip-vuln --skip-udp
```

The wrapper performs multiple probes and can take longer than the initial
15-minute triage window. Start it only after checking its current options and
scope; use its output as leads to verify manually. Do not launch the
Testday.md example's parallel all-host scans or default `--script vuln` pass
in an exam. Its `report` commands and report generation are not provided by
this repository; use `target.md` and the report template instead. Keep the
separate tool's optional dependencies out of the default Kali install.

If you clone the separate project, run it from a host workspace so output
stays per host:

```sh
HUSKY_RECON=/home/kali/dev/oscp-husky/husky-recon
TARGET=192.0.2.10
OUT="$PWD/oscp-work/targets/win01/recon"
sudo "$PWD/.venv/bin/python3" "$HUSKY_RECON/huskyrecon.py" "$TARGET" \
  -o "$OUT" --skip-vuln --skip-udp
```

This assumes launch from the repository root and a clone at that path. Review
the summary against raw output; a flagged CVE is not proof of access. Husky's
older `OSCPv.2/recon/Recon.sh` overlaps with this pipeline; choose one per
host, not both.

Its `toolbox.sh` is under `imaging kali/toolbox.sh`, not the repo root, and
downloads third-party tools; inspect its URLs and contents before running it.
This repo does not silently install or pretend to provide missing commands.
Use the existing `oscp-scripts/new-target.sh`, per-host `target.md`, and
`exam-report/template.md` for reporting. Neither Husky checkout includes
`report.py` or a `report` CLI.

Don’t run both recon scripts for the same host; duplicate scans waste time.
Keep one raw scan set, one concise service map and one report trail per host.
Use the source scripts as optional lab aids, not as a substitute for checking
the current Exam Guide.

## Practice loop and report rules

Husky’s reflection emphasizes disciplined, unaided practice: attempt a
machine without a walkthrough, make a report from your evidence, identify
which phase stalled, then repeat later without notes. Apply that as a short
learning loop: **blind attempt → report → review the weakest stage → targeted
practice → unaided redo**. Take breaks and protect sleep during the study
period; a frantic checklist run is not evidence of mastery.

For the exam, prioritize the objectives shown in the live control panel.
OffSec requires a reproducible attack report, proof read from its original
location, and a screenshot showing proof contents and target IP together.
Submit proof in the control panel before the exam ends. Current requirements:
[OSCP+ Exam Guide](https://help.offsec.com/hc/en-us/articles/360040165632-OSCP-Exam-Guide)
and [Reporting Requirements](https://help.offsec.com/hc/en-us/articles/360046787731-OSCP-Reporting-Requirements).
OffSec uses scaled scoring for attempts from 1 December 2026; do not rely on
older raw-point thresholds or third-party claims about likely exam content.

Use [this repo’s report outline](../exam-report/template.md) for practice and
the current official template for an exam. A report entry should state
starting context → evidence → exact steps → result/impact → proof, with links
to its command logs and screenshots.

## Sources

- TheHuskyHacker, [OSCPv.2 workflow and scripts](https://github.com/TheHuskyHacker/OSCPv.2/tree/7af76a68c2655c5b3c4c3b25e4d0035970fbbcae), revision checked 2026-12-06.
- TheHuskyHacker, [Guide to OSCP: Things I Learned Along the Way from Failure](https://medium.com/@TheHuskyHacker/guide-to-ocsp-things-i-learned-along-the-way-from-failure-287126fb8b15), 2026-02-06; study and practice advice. Exam/tool claims superseded by current OffSec sources.
- OffSec, [OSCP+ Exam Guide](https://help.offsec.com/hc/en-us/articles/360040165632-OSCP-Exam-Guide), checked 2026-12-06.
- OffSec, [OSCP+ Reporting Requirements](https://help.offsec.com/hc/en-us/articles/360046787731-OSCP-Reporting-Requirements), checked 2026-12-06.
- Kali, [WhatWeb](https://www.kali.org/tools/whatweb/), [Gobuster](https://www.kali.org/tools/gobuster/), [ExploitDB](https://www.kali.org/tools/exploitdb/), [DIRB](https://www.kali.org/tools/dirb/), [ffuf](https://www.kali.org/tools/ffuf/) and [SecLists](https://www.kali.org/tools/seclists/) package references, checked 2026-12-06.
- Kali, [NetExec](https://www.kali.org/tools/netexec/), [enum4linux-ng](https://www.kali.org/tools/enum4linux-ng/) and [snmpcheck](https://www.kali.org/tools/snmpcheck/) package references, checked 2026-12-06.
- TheHuskyHacker, [husky-recon README and dependencies](https://github.com/TheHuskyHacker/husky-recon/blob/main/README.md), checked 2026-12-06.
