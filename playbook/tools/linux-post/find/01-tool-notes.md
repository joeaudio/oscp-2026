# find

[← Prev: bash](../bash/01-tool-notes.md) · [↑ Linux post-access](../README.md) · [All tool categories](../../README.md) · [Next: getcap →](../getcap/01-tool-notes.md)

Category: linux-post

MANPAGE: find

Manual lookup: man find when a local page exists; otherwise use the tool's --help and the upstream link below.

Upstream documentation: [https://man7.org/linux/man-pages/man1/find.1.html](https://man7.org/linux/man-pages/man1/find.1.html)

Canonical workflow: see [the command index](../../../04-command-index.md) and its stage sheet. Set TARGET, HOSTDIR, and other values from the in-scope host first.

## Common examples

```bash
# Find SUID files on the current filesystem; inspect owner/mode and verify candidates manually.
find / -xdev -type f -perm -4000 -printf '%m %u:%g %p\n' 2>/dev/null
# Find readable application/config files in likely locations without traversing the whole filesystem.
find /home /opt /var/www -maxdepth 4 -type f -readable -ls 2>/dev/null
```

Record timestamp, exact command, output path, relevant result, and next check in the host stage notes. Keep secrets and raw target data private.

[← Prev: bash](../bash/01-tool-notes.md) · [↑ Linux post-access](../README.md) · [All tool categories](../../README.md) · [Next: getcap →](../getcap/01-tool-notes.md)
