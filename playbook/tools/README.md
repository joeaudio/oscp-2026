# Tool library

![Tools pixel-art banner](../../docs/assets/banners/playbook-tools-README.svg)

[↑ Exam playbook](../README.md) · [Browse categories](#contents)

## Contents

- [Network reconnaissance](network-recon/README.md)
- [Web testing](web/README.md)
- [SMB, RPC, LDAP, SNMP, and NFS](smb-rpc-ldap/README.md)
- [Remote access and shells](remote-access/README.md)
- [Active Directory](ad/README.md)
- [Database clients](databases/README.md)
- [Linux post-access](linux-post/README.md)
- [Windows post-access](windows-post/README.md)
- [Credential analysis](credential-analysis/README.md)
- [Encoding and cryptography](encoding-crypto/README.md)
- [Exploitation references](exploitation/README.md)
- [Version and exploit research](research/README.md)
- [Evidence and reporting](reporting/README.md)
- [Tool availability check](#tool-availability-check)
- [Local man pages](#local-man-page-files)

## How to find commands

Each tool has a dedicated category folder and the shared filename `01-tool-notes.md`. Find all tool notes with:

```bash
rg --files playbook/tools -g 01-tool-notes.md | sort
```

Search command examples by technique or tool name:

```bash
rg -n 'kerberoast|GetUserSPNs|rpcclient|smbclient' playbook/tools
rg -n 'nmap|gobuster|searchsploit' playbook/tools
```

The stage sheets explain which tool to use next and what its results mean. Tool notes are a syntax lookup; tool presence never establishes exam permission.

## Tool availability check

```bash
bash playbook/scripts/check-tooling.sh
```

This read-only check compares selected commands with installed packages and the local APT cache. It does not refresh metadata, install or update tools, or decide whether a feature is allowed.

## Local man-page files

Export local man-page snapshots where available:

```bash
bash playbook/scripts/export-manpages.sh
```

The exporter makes no network request and writes ignored `MANPAGE.local.txt` files beside the matching tool note. Otherwise use the linked upstream documentation or the installed `--help` output.

[↑ Back to top](#tool-library) · [Exam playbook](../README.md)
