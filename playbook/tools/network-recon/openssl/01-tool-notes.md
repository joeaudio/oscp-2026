# openssl

[← Prev: nmap](../nmap/01-tool-notes.md) · [↑ Network reconnaissance](../README.md) · [All tool categories](../../README.md) · [Next: proxychains-ng →](../proxychains-ng/01-tool-notes.md)

Category: network-recon

MANPAGE: openssl

Manual lookup: man openssl when a local page exists; otherwise use the tool's --help and the upstream link below.

Upstream documentation: [https://docs.openssl.org/](https://docs.openssl.org/)

Canonical workflow: see [the command index](../../../04-command-index.md) and its stage sheet. Set TARGET, HOSTDIR, and other values from the in-scope host first.

## Common examples

```bash
# Inspect certificate and TLS negotiation on the observed TLS service.
openssl s_client -connect "$TARGET:443" -servername "$DOMAIN" -showcerts </dev/null
# Calculate a digest to check local file integrity.
openssl dgst -sha256 ./candidate.bin
```

Record timestamp, exact command, output path, relevant result, and next check in the host stage notes. Keep secrets and raw target data private.

[← Prev: nmap](../nmap/01-tool-notes.md) · [↑ Network reconnaissance](../README.md) · [All tool categories](../../README.md) · [Next: proxychains-ng →](../proxychains-ng/01-tool-notes.md)
