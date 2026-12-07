# ftp

[← Prev: dig](../dig/01-tool-notes.md) · [↑ Network reconnaissance](../README.md) · [All tool categories](../../README.md) · [Next: iproute2 →](../iproute2/01-tool-notes.md)

Category: network-recon

MANPAGE: ftp

Manual lookup: man ftp when installed; otherwise use --help and the upstream documentation.

Upstream documentation: [https://man7.org/linux/man-pages/man1/ftp.1.html](https://man7.org/linux/man-pages/man1/ftp.1.html)

Use only when its service or local-enumeration context is established. Set placeholders from evidence; record the command, result, and next check in private stage notes.

## Common examples and limits

```bash
# Connect to this observed service using one supplied/confirmed account.
ftp "$TARGET"
# Use anonymous login only when explicitly offered.
```

[← Prev: dig](../dig/01-tool-notes.md) · [↑ Network reconnaissance](../README.md) · [All tool categories](../../README.md) · [Next: iproute2 →](../iproute2/01-tool-notes.md)
