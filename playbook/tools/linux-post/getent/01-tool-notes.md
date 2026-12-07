# getent

[← Prev: getcap](../getcap/01-tool-notes.md) · [↑ Linux post-access](../README.md) · [All tool categories](../../README.md) · [Next: groups →](../groups/01-tool-notes.md)

Category: linux-post

MANPAGE: getent

Manual lookup: man getent when installed; otherwise use --help and the upstream documentation.

Upstream documentation: [https://man7.org/linux/man-pages/man1/getent.1.html](https://man7.org/linux/man-pages/man1/getent.1.html)

Use only when its service or local-enumeration context is established. Set placeholders from evidence; record the command, result, and next check in private stage notes.

## Common examples and limits

```bash
# Enumerate local/directory-backed account names from the system's configured NSS sources.
getent passwd
# Enumerate available group names and members from configured NSS sources.
getent group
```

[← Prev: getcap](../getcap/01-tool-notes.md) · [↑ Linux post-access](../README.md) · [All tool categories](../../README.md) · [Next: groups →](../groups/01-tool-notes.md)
