# powerview

[← Prev: powershell-empire](../powershell-empire/01-tool-notes.md) · [↑ Active Directory](../README.md) · [All tool categories](../../README.md) · [Next: printspoofer →](../printspoofer/01-tool-notes.md)

Category: ad

MANPAGE: NONE

Manual lookup: no local man page is expected; inspect the installed --help and the upstream documentation below.

Upstream documentation: [https://github.com/PowerShellMafia/PowerSploit/tree/master/Recon](https://github.com/PowerShellMafia/PowerSploit/tree/master/Recon)

Canonical workflow: see [the command index](../../../04-command-index.md) and its stage sheet. Set TARGET, HOSTDIR, and other values from the in-scope host first.

## Common examples

```powershell
# Confirm the current domain context from the authorized Windows session.
Get-Domain
# Query names/descriptions for users and keep output private.
Get-DomainUser | Select-Object samaccountname,description
# List domain groups to guide a focused membership query.
Get-DomainGroup | Select-Object name
# Identify users with SPNs as candidates for a targeted Kerberos check.
Get-DomainUser -SPN | Select-Object samaccountname,serviceprincipalname
```

Record timestamp, exact command, output path, relevant result, and next check in the host stage notes. Keep secrets and raw target data private.

[← Prev: powershell-empire](../powershell-empire/01-tool-notes.md) · [↑ Active Directory](../README.md) · [All tool categories](../../README.md) · [Next: printspoofer →](../printspoofer/01-tool-notes.md)
