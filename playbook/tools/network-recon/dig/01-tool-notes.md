# dig

[← Prev: curl](../curl/01-tool-notes.md) · [↑ Network reconnaissance](../README.md) · [All tool categories](../../README.md) · [Next: ftp →](../ftp/01-tool-notes.md)

Category: network-recon

MANPAGE: dig

Manual lookup: man dig when a local page exists; otherwise use the tool's --help and the upstream link below.

Upstream documentation: [https://bind9.readthedocs.io/](https://bind9.readthedocs.io/)

Canonical workflow: see [the command index](../../../04-command-index.md) and its stage sheet. Set TARGET, HOSTDIR, and other values from the in-scope host first.

## Common examples

```bash
# Query common records from the confirmed domain controller.
dig +noall +answer @"$DC" "$DOMAIN" SOA
# Query this DNS record from the named resolver and record the answer.
dig +noall +answer @"$DC" "$DOMAIN" NS
# Reverse lookup may reveal a hostname or naming convention.
dig +noall +answer @"$DC" -x "$TARGET"
# One transfer check; a refusal is a normal result.
dig +noall +answer @"$DC" "$DOMAIN" AXFR
# Query a specific hostname found in evidence.
dig +noall +answer @"$DC" "HOST.$DOMAIN" A
# Compare with the Kali-configured resolver.
dig +noall +answer "$DOMAIN" A
```

Record timestamp, exact command, output path, relevant result, and next check in the host stage notes. Keep secrets and raw target data private.

[← Prev: curl](../curl/01-tool-notes.md) · [↑ Network reconnaissance](../README.md) · [All tool categories](../../README.md) · [Next: ftp →](../ftp/01-tool-notes.md)
