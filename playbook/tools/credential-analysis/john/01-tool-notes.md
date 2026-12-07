# john

[← Prev: hashcat](../hashcat/01-tool-notes.md) · [↑ Credential analysis](../README.md) · [All tool categories](../../README.md) · [Next: seclists →](../seclists/01-tool-notes.md)

Category: credential-analysis

MANPAGE: john

Manual lookup: man john when a local page exists; otherwise use the tool's --help and the upstream link below.

Upstream documentation: [https://www.openwall.com/john/doc/](https://www.openwall.com/john/doc/)

Canonical workflow: see [the command index](../../../04-command-index.md) and its stage sheet. Set TARGET, HOSTDIR, and other values from the in-scope host first.

## Common examples

```bash
# Analyze an obtained hash offline; this does not test a live login.
john --wordlist="$PASSWORD_LIST" "$HOSTDIR/02-enumeration/credentials/hash.txt"
# Analyze an obtained hash offline; this does not test a live login.
john --show "$HOSTDIR/02-enumeration/credentials/hash.txt"
```

Record timestamp, exact command, output path, relevant result, and next check in the host stage notes. Keep secrets and raw target data private.

[← Prev: hashcat](../hashcat/01-tool-notes.md) · [↑ Credential analysis](../README.md) · [All tool categories](../../README.md) · [Next: seclists →](../seclists/01-tool-notes.md)
