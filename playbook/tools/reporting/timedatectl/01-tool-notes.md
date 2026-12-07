# timedatectl

[← Prev: script](../script/01-tool-notes.md) · [↑ Evidence and reporting](../README.md) · [All tool categories](../../README.md)

Category: reporting

MANPAGE: timedatectl

Manual lookup: man timedatectl when a local page exists; otherwise use the tool's --help and the upstream link below.

Upstream documentation: [https://man7.org/linux/man-pages/man1/timedatectl.1.html](https://man7.org/linux/man-pages/man1/timedatectl.1.html)

Canonical workflow: see [the command index](../../../04-command-index.md) and its stage sheet. Set TARGET, HOSTDIR, and other values from the in-scope host first.

## Common examples

```bash
# Record or verify local time for evidence timestamps.
timedatectl status
# Record or verify local time for evidence timestamps.
date -Is
```

Record timestamp, exact command, output path, relevant result, and next check in the host stage notes. Keep secrets and raw target data private.

[← Prev: script](../script/01-tool-notes.md) · [↑ Evidence and reporting](../README.md) · [All tool categories](../../README.md)
