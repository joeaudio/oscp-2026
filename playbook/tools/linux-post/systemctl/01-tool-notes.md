# systemctl

[← Prev: sudo](../sudo/01-tool-notes.md) · [↑ Linux post-access](../README.md) · [All tool categories](../../README.md) · [Next: tee →](../tee/01-tool-notes.md)

Category: linux-post

MANPAGE: systemctl

Manual lookup: man systemctl when a local page exists; otherwise use the tool's --help and the upstream link below.

Upstream documentation: [https://man7.org/linux/man-pages/man1/systemctl.1.html](https://man7.org/linux/man-pages/man1/systemctl.1.html)

Canonical workflow: see [the command index](../../../04-command-index.md) and its stage sheet. Set TARGET, HOSTDIR, and other values from the in-scope host first.

## Common examples

```bash
# List active services to identify daemons and their state.
systemctl --type=service --state=running
# List scheduled systemd timers that may run scripts or maintenance tasks.
systemctl list-timers --all
```

Record timestamp, exact command, output path, relevant result, and next check in the host stage notes. Keep secrets and raw target data private.

[← Prev: sudo](../sudo/01-tool-notes.md) · [↑ Linux post-access](../README.md) · [All tool categories](../../README.md) · [Next: tee →](../tee/01-tool-notes.md)
