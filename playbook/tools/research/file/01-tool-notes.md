# file

[← Prev: dpkg-query](../dpkg-query/01-tool-notes.md) · [↑ Version and exploit research](../README.md) · [All tool categories](../../README.md) · [Next: gcc →](../gcc/01-tool-notes.md)

Category: research

MANPAGE: file

Manual lookup: man file when a local page exists; otherwise use the tool's --help and the upstream link below.

Upstream documentation: [https://man7.org/linux/man-pages/man1/file.1.html](https://man7.org/linux/man-pages/man1/file.1.html)

Canonical workflow: see [the command index](../../../04-command-index.md) and its stage sheet. Set TARGET, HOSTDIR, and other values from the in-scope host first.

## Common examples

```bash
# Identify file type or inspect a bounded set of printable strings.
file ./candidate.py
# Identify file type or inspect a bounded set of printable strings.
file ./evidence.bin
```

Record timestamp, exact command, output path, relevant result, and next check in the host stage notes. Keep secrets and raw target data private.

[← Prev: dpkg-query](../dpkg-query/01-tool-notes.md) · [↑ Version and exploit research](../README.md) · [All tool categories](../../README.md) · [Next: gcc →](../gcc/01-tool-notes.md)
