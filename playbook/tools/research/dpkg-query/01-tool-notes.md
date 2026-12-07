# dpkg-query

[← Prev: apt-cache](../apt-cache/01-tool-notes.md) · [↑ Version and exploit research](../README.md) · [All tool categories](../../README.md) · [Next: file →](../file/01-tool-notes.md)

Category: research

MANPAGE: dpkg-query

Manual lookup: man dpkg-query when installed; otherwise use --help and the upstream documentation.

Upstream documentation: [https://manpages.debian.org/dpkg-query](https://manpages.debian.org/dpkg-query)

Use only when its service or local-enumeration context is established. Set placeholders from evidence; record the command, result, and next check in private stage notes.

## Common examples and limits

```bash
# Check local package/tool details before relying on this installation.
dpkg-query -W PACKAGE
```

[← Prev: apt-cache](../apt-cache/01-tool-notes.md) · [↑ Version and exploit research](../README.md) · [All tool categories](../../README.md) · [Next: file →](../file/01-tool-notes.md)
