# ss

[← Prev: sed](../sed/01-tool-notes.md) · [↑ Linux post-access](../README.md) · [All tool categories](../../README.md) · [Next: sudo →](../sudo/01-tool-notes.md)

Category: linux-post

MANPAGE: ss

Manual lookup: man ss when a local page exists; otherwise use the tool's --help and the upstream link below.

Upstream documentation: [https://man7.org/linux/man-pages/man8/ss.8.html](https://man7.org/linux/man-pages/man8/ss.8.html)

Canonical workflow: see [the command index](../../../04-command-index.md) and its stage sheet. Set TARGET, HOSTDIR, and other values from the in-scope host first.

## Common examples

```bash
# Inspect the local interface, route, or listener to understand connectivity.
ss -lntup
# Record listening ports and owning processes.
```

Record timestamp, exact command, output path, relevant result, and next check in the host stage notes. Keep secrets and raw target data private.

[← Prev: sed](../sed/01-tool-notes.md) · [↑ Linux post-access](../README.md) · [All tool categories](../../README.md) · [Next: sudo →](../sudo/01-tool-notes.md)
