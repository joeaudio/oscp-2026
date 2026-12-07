# NetExec (`nxc`)

[← Prev: mimikatz](../mimikatz/01-tool-notes.md) · [↑ Active Directory](../README.md) · [All tool categories](../../README.md) · [Next: powershell-empire →](../powershell-empire/01-tool-notes.md)

Category: ad

MANPAGE: NONE

Manual lookup: no man page is expected; use `nxc --help`, `nxc smb --help`, and the linked documentation for the installed release.

Upstream documentation: [https://www.netexec.wiki/](https://www.netexec.wiki/)

Exam status: the current FAQ names CrackMapExec, not NetExec. Treat NetExec as an unlisted tool: inspect the exact feature and current rules before exam use. These examples use one observed host and one known credential; they do not use user/password lists, modules, command execution, or broad CIDRs.

## Check release and syntax

```bash
# Record the NetExec release; options can differ between releases.
nxc --version
# List protocol modules and global command-line options.
nxc --help
# Read the SMB-specific flags before selecting an enumeration action.
nxc smb --help
```

## One-host SMB examples

```bash
# Check SMB dialect/signing/OS metadata without credentials.
nxc smb "$TARGET"
# Test anonymous share listing on this one host.
nxc smb "$TARGET" -u '' -p '' --shares
# Use one known credential. Password is visible in process arguments; use only on private Kali.
read -r -s -p 'Known password: ' PASS; printf '\n'
# Check share visibility on this single host with the one known credential.
nxc smb "$TARGET" -u "$USER" -p "$PASS" --shares
# Clear the local shell variable after the client exits; the process argument was visible while it ran.
unset PASS
# Check one known account's session with a supplied NT hash, if that hash was obtained in scope.
nxc smb "$TARGET" -u "$USER" -H "$NT_HASH" --shares
# Query one host with a confirmed domain name and known account.
read -r -s -p 'Known password: ' PASS; printf '\n'
# Recheck this host's share access with the confirmed domain/account context.
nxc smb "$TARGET" -d "$DOMAIN" -u "$USER" -p "$PASS" --shares
# Clear the local variable after the command completes.
unset PASS
```

Treat `Pwn3d!`/admin indicators as tool output, not proof of a useful path. Confirm access with a protocol client and capture a shell/proof only through the required process. Do not use `-x`, `-X`, `--exec-method`, `--continue-on-success`, module flags, user/password files, or subnet targets in the exam path. NXC can run remote commands and modules; avoid those functions. The tool may save credentials or host data in a local database: inspect its configuration and keep its database private.

## What to record

Record exact release, target, authentication type (never the secret), share names and rights, output, timestamp, and next action in private AD notes. If the login fails, verify the domain/username format once and continue to LDAP/RPC or another observed service.

[← Prev: mimikatz](../mimikatz/01-tool-notes.md) · [↑ Active Directory](../README.md) · [All tool categories](../../README.md) · [Next: powershell-empire →](../powershell-empire/01-tool-notes.md)
