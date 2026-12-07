# hashcat

[← Prev: crackstation](../crackstation/01-tool-notes.md) · [↑ Credential analysis](../README.md) · [All tool categories](../../README.md) · [Next: john →](../john/01-tool-notes.md)

Category: credential-analysis

MANPAGE: hashcat

Manual lookup: man hashcat when a local page exists; otherwise use the tool's --help and the upstream link below.

Upstream documentation: [https://hashcat.net/wiki/](https://hashcat.net/wiki/)

Canonical workflow: see [the command index](../../../04-command-index.md) and its stage sheet. Set TARGET, HOSTDIR, and other values from the in-scope host first.

## Common examples

```bash
# Analyze an obtained hash offline; this does not test a live login.
hashcat -m 13100 -a 0 "$HOSTDIR/02-enumeration/credentials/kerberoast-hashes.txt" "$PASSWORD_LIST"
# Analyze an obtained hash offline; this does not test a live login.
hashcat -m 13100 --show "$HOSTDIR/02-enumeration/credentials/kerberoast-hashes.txt"
```

Record timestamp, exact command, output path, relevant result, and next check in the host stage notes. Keep secrets and raw target data private.

[← Prev: crackstation](../crackstation/01-tool-notes.md) · [↑ Credential analysis](../README.md) · [All tool categories](../../README.md) · [Next: john →](../john/01-tool-notes.md)
