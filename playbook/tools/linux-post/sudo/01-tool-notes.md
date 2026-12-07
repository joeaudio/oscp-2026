# sudo

[← Prev: ss](../ss/01-tool-notes.md) · [↑ Linux post-access](../README.md) · [All tool categories](../../README.md) · [Next: systemctl →](../systemctl/01-tool-notes.md)

Category: linux-post

MANPAGE: sudo

Manual lookup: man sudo when a local page exists; otherwise use the tool's --help and the upstream link below.

Upstream documentation: [https://man7.org/linux/man-pages/man8/sudo.8.html](https://man7.org/linux/man-pages/man8/sudo.8.html)

Canonical workflow: see [the command index](../../../04-command-index.md) and its stage sheet. Set TARGET, HOSTDIR, and other values from the in-scope host first.

## Common examples

```bash
# List commands this account may run through sudo; inspect exact paths/arguments next.
sudo -l
# Check each listed command, arguments, path, and user context.
```

Record timestamp, exact command, output path, relevant result, and next check in the host stage notes. Keep secrets and raw target data private.

[← Prev: ss](../ss/01-tool-notes.md) · [↑ Linux post-access](../README.md) · [All tool categories](../../README.md) · [Next: systemctl →](../systemctl/01-tool-notes.md)
