# getcap

[← Prev: find](../find/01-tool-notes.md) · [↑ Linux post-access](../README.md) · [All tool categories](../../README.md) · [Next: getent →](../getent/01-tool-notes.md)

Category: linux-post

MANPAGE: getcap

Manual lookup: man getcap when a local page exists; otherwise use the tool's --help and the upstream link below.

Upstream documentation: [https://man7.org/linux/man-pages/man8/getcap.8.html](https://man7.org/linux/man-pages/man8/getcap.8.html)

Canonical workflow: see [the command index](../../../04-command-index.md) and its stage sheet. Set TARGET, HOSTDIR, and other values from the in-scope host first.

## Common examples

```bash
# Enumerate file capabilities in likely executable locations; review paths/owners and verify manually.
getcap -r /usr/bin /usr/local/bin /opt 2>/dev/null
```

Record timestamp, exact command, output path, relevant result, and next check in the host stage notes. Keep secrets and raw target data private.

[← Prev: find](../find/01-tool-notes.md) · [↑ Linux post-access](../README.md) · [All tool categories](../../README.md) · [Next: getent →](../getent/01-tool-notes.md)
