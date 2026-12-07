# date

[← Prev: 7zip](../7zip/01-tool-notes.md) · [↑ Evidence and reporting](../README.md) · [All tool categories](../../README.md) · [Next: md5sum →](../md5sum/01-tool-notes.md)

Category: reporting

MANPAGE: date

Manual lookup: man date when a local page exists; otherwise use the tool's --help and the upstream link below.

Upstream documentation: [https://man7.org/linux/man-pages/man1/date.1.html](https://man7.org/linux/man-pages/man1/date.1.html)

Canonical workflow: see [the command index](../../../04-command-index.md) and its stage sheet. Set TARGET, HOSTDIR, and other values from the in-scope host first.

## Common examples

```bash
# Record or verify local time for evidence timestamps.
date -Is
# Record or verify local time for evidence timestamps.
date -u +%Y%m%dT%H%M%SZ
```

Record timestamp, exact command, output path, relevant result, and next check in the host stage notes. Keep secrets and raw target data private.

[← Prev: 7zip](../7zip/01-tool-notes.md) · [↑ Evidence and reporting](../README.md) · [All tool categories](../../README.md) · [Next: md5sum →](../md5sum/01-tool-notes.md)
