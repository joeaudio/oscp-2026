# rubeus

[← Prev: responder](../responder/01-tool-notes.md) · [↑ Active Directory](../README.md) · [All tool categories](../../README.md) · [Next: sharphound →](../sharphound/01-tool-notes.md)

Category: ad

MANPAGE: NONE

Manual lookup: no local man page is expected; inspect the installed --help and the upstream documentation below.

Upstream documentation: [https://github.com/GhostPack/Rubeus](https://github.com/GhostPack/Rubeus)

Canonical workflow: see [the command index](../../../04-command-index.md) and its stage sheet. Set TARGET, HOSTDIR, and other values from the in-scope host first.

## Common examples

```powershell
# Read the local Rubeus command list; inspect exact release and allowed operation first.
.\Rubeus.exe help
# In an authorized lab, request SPN ticket material only when supported by evidence; save it in a private user folder.
.\Rubeus.exe kerberoast /outfile:"$env:USERPROFILE\Documents\spn-hashes.txt"
# Inspect output and protect ticket hashes as credentials.
```

Record timestamp, exact command, output path, relevant result, and next check in the host stage notes. Keep secrets and raw target data private.

[← Prev: responder](../responder/01-tool-notes.md) · [↑ Active Directory](../README.md) · [All tool categories](../../README.md) · [Next: sharphound →](../sharphound/01-tool-notes.md)
