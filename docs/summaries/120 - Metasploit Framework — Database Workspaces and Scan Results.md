---
title: "Metasploit Framework — Database Workspaces and Scan Results"
clip: pwk-120
tags:
  - oscp/pwk-video
  - oscp/database-services
---
# Metasploit Framework — Database Workspaces and Scan Results

[← Metasploit: WebDAV Scanner and Inherited Scope](119%20-%20Metasploit%20Framework%20%E2%80%94%20WebDAV%20Scanner%20and%20Inherited%20Scope.md) · [↑ Summary index](README.md) · [Docs home](../README.md) · [Metasploit: Match an Exploit and Configure a Payload →](121%20-%20Metasploit%20Framework%20%E2%80%94%20Match%20an%20Exploit%20and%20Configure%20a%20Payload.md)

**Search tags:** #oscp/clip/pwk-120 #oscp/bok/metasploit-framework #oscp/database-services

## Contents

- [Summary](#summary)
- [Interpretation](#interpretation)
- [Exam workflow](#exam-workflow)
- [Commands](#commands)
- [References](#references)

## Summary

- Metasploit's database stores host and service observations so you can query scan results instead of relying on terminal scrollback.
- The clip lists hosts, runs `db_nmap` with Nmap's top ports, then queries `services -p 443`; `db_nmap` runs Nmap and imports its results into the active workspace.
- Database records are only as current and complete as the scans imported into that workspace. They are evidence of observations, not proof that a service remains reachable.
- The lesson's range scan is lab material. Confirm target scope and current Metasploit exam limits before using `db_nmap` on an exam host.

## Interpretation

- `hosts` lists known hosts; `services -p 443` filters recorded services on TCP/UDP port 443. An empty result can mean the scan missed the service or the wrong workspace/database is active.
- `--top-ports 20` limits ports, not targets. Make scan scope explicit and preserve Nmap output separately when it is useful for reporting.

## Exam workflow

1. Check `db_status` and select the intended workspace; identify the one authorized target and the question the scan should answer.
2. Run a narrow Nmap check through `db_nmap` only if current exam rules permit the Metasploit invocation; `--top-ports 20` is a limited first pass, not comprehensive coverage.
3. Review imported hosts/services and query the property of interest, such as TCP/443.
4. Corroborate important findings against saved scan output or a focused direct check; note scan date and workspace.
5. If database services are unavailable, use a permitted standalone Nmap workflow and save its output directly rather than delaying enumeration to repair Metasploit.

## Commands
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


## References

- [Current OSCP+ Exam Guide](https://help.offsec.com/hc/en-us/articles/360040165632-OSCP-Exam-Guide)

[← Metasploit: WebDAV Scanner and Inherited Scope](119%20-%20Metasploit%20Framework%20%E2%80%94%20WebDAV%20Scanner%20and%20Inherited%20Scope.md) · [↑ Summary index](README.md) · [Docs home](../README.md) · [Metasploit: Match an Exploit and Configure a Payload →](121%20-%20Metasploit%20Framework%20%E2%80%94%20Match%20an%20Exploit%20and%20Configure%20a%20Payload.md)
