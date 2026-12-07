# netcat

[← Prev: iproute2](../iproute2/01-tool-notes.md) · [↑ Network reconnaissance](../README.md) · [All tool categories](../../README.md) · [Next: nmap →](../nmap/01-tool-notes.md)

Category: network-recon

MANPAGE: nc

Manual lookup: man nc when a local page exists; otherwise use the tool's --help and the upstream link below.

Upstream documentation: [https://man.openbsd.org/nc.1](https://man.openbsd.org/nc.1)

Canonical workflow: see [the command index](../../../04-command-index.md) and its stage sheet. Set TARGET, HOSTDIR, and other values from the in-scope host first.

## Common examples

```bash
# Use this socket/terminal helper only in the isolated lab workflow described below.
nc -nv "$TARGET" 21
# Use this socket/terminal helper only in the isolated lab workflow described below.
nc -nv "$TARGET" 25
# Use this socket/terminal helper only in the isolated lab workflow described below.
nc -nv "$TARGET" 110
# Use this socket/terminal helper only in the isolated lab workflow described below.
nc -nv "$TARGET" 143
```

Record timestamp, exact command, output path, relevant result, and next check in the host stage notes. Keep secrets and raw target data private.

[← Prev: iproute2](../iproute2/01-tool-notes.md) · [↑ Network reconnaissance](../README.md) · [All tool categories](../../README.md) · [Next: nmap →](../nmap/01-tool-notes.md)
