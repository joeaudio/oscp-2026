# impacket-smbclient

[← Prev: impacket-secretsdump](../impacket-secretsdump/01-tool-notes.md) · [↑ Active Directory](../README.md) · [All tool categories](../../README.md) · [Next: impacket-smbexec →](../impacket-smbexec/01-tool-notes.md)

Category: ad

MANPAGE: NONE

Manual lookup: no local man page is expected; inspect the installed --help and the upstream documentation below.

Upstream documentation: [https://github.com/fortra/impacket/tree/master/examples](https://github.com/fortra/impacket/tree/master/examples)

Canonical workflow: see [the command index](../../../04-command-index.md) and its stage sheet. Set TARGET, HOSTDIR, and other values from the in-scope host first.

## Common examples

```bash
# Check command syntax and authentication options for the installed Impacket release.
impacket-smbclient -h
# Connect to one observed SMB host using a known account; verify whether the client prompts for a password.
impacket-smbclient "$DOMAIN/$USER@$TARGET"
```

Record timestamp, exact command, output path, relevant result, and next check in the host stage notes. Keep secrets and raw target data private.

[← Prev: impacket-secretsdump](../impacket-secretsdump/01-tool-notes.md) · [↑ Active Directory](../README.md) · [All tool categories](../../README.md) · [Next: impacket-smbexec →](../impacket-smbexec/01-tool-notes.md)
