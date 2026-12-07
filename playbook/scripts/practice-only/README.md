# Practice-lab helpers

![Lab Only pixel-art banner](../../../docs/assets/banners/playbook-scripts-practice-only-README.svg)

[↑ Playbook helpers](../README.md) · [Exam playbook](../../README.md) · [Home](../../../README.md)

These helpers operate only in an authorized isolated lab. They are not exam automation. During the exam, use the manual, single-target commands in the cheat sheets; the current rules prohibit automatic exploitation, mass vulnerability scanning, spoofing, and AI assistance.

## Contents

- [Single-subnet lab discovery](#single-subnet-discovery)
- [Known-credential SMB recheck](#recheck-one-known-smb-credential)
- [Offline candidate generation](#build-offline-candidates-from-practice-notes)

## Single-subnet discovery

`recon-subnet-lab.sh` accepts one RFC1918 IPv4 subnet up to 256 addresses and runs only Nmap host discovery. It prompts for `LAB ONLY` and writes to the ignored target folder. It does not port-scan or run vulnerability scripts.

## Recheck one known SMB credential

Create `work/targets/LAB/08-lateral-movement/targets.txt` with one explicit private IPv4 address per line. Run:

```bash
DOMAIN=LAB_DOMAIN AD_USER=KNOWN_USER \
  bash playbook/scripts/practice-only/recheck-smb-known-credential.sh LAB
```

The script prompts once for a known password, stores it briefly in a mode-600 temporary `smbclient` authentication file, checks share access on the listed hosts, and deletes the temporary file on exit. It does not try a password list or a username list. Use known credentials only; do not use this in the exam.

## Build offline candidates from practice notes

Put one observed lab fact per line in `work/targets/LAB/02-enumeration/credentials/facts.txt`. Optional user-chosen suffixes go in the sibling `suffixes.txt`. Then run:

```bash
python3 playbook/scripts/practice-only/make-wordlist.py LAB
```

It writes a mode-600 candidate file with case variants and only the suffixes you supplied. It has a 20,000-candidate limit and performs no login or hash tests. Do not put personal details, exam data, or real credentials in these files. Never connect a generated list to an online login attempt during the exam.

[↑ Playbook helpers](../README.md) · [Exam playbook](../../README.md) · [Home](../../../README.md)
