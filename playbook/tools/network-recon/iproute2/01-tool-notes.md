# iproute2

[← Prev: ftp](../ftp/01-tool-notes.md) · [↑ Network reconnaissance](../README.md) · [All tool categories](../../README.md) · [Next: netcat →](../netcat/01-tool-notes.md)

Category: network-recon

MANPAGE: ip

Manual lookup: man ip when a local page exists; otherwise use the tool's --help and the upstream link below.

Upstream documentation: [https://man7.org/linux/man-pages/man8/ip.8.html](https://man7.org/linux/man-pages/man8/ip.8.html)

Canonical workflow: see [the command index](../../../04-command-index.md) and its stage sheet. Set TARGET, HOSTDIR, and other values from the in-scope host first.

## Common examples

```bash
# Inspect the local interface, route, or listener to understand connectivity.
ip -br addr
# Inspect the local interface, route, or listener to understand connectivity.
ip route
# Inspect the local interface, route, or listener to understand connectivity.
ip route get "$TARGET"
```

Record timestamp, exact command, output path, relevant result, and next check in the host stage notes. Keep secrets and raw target data private.

[← Prev: ftp](../ftp/01-tool-notes.md) · [↑ Network reconnaissance](../README.md) · [All tool categories](../../README.md) · [Next: netcat →](../netcat/01-tool-notes.md)
