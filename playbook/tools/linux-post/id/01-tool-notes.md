# id

[← Prev: hostname](../hostname/01-tool-notes.md) · [↑ Linux post-access](../README.md) · [All tool categories](../../README.md) · [Next: linpeas →](../linpeas/01-tool-notes.md)

Category: linux-post

MANPAGE: id

Manual lookup: man id when a local page exists; otherwise use the tool's --help and the upstream link below.

Upstream documentation: [https://man7.org/linux/man-pages/man1/id.1.html](https://man7.org/linux/man-pages/man1/id.1.html)

Canonical workflow: see [the command index](../../../04-command-index.md) and its stage sheet. Set TARGET, HOSTDIR, and other values from the in-scope host first.

## Common examples

```bash
# Identify effective user/group IDs and privileges for this shell.
id
# List supplementary groups that may affect file or service permissions.
groups
# Print the current account name for notes and proof context.
whoami
```

Record timestamp, exact command, output path, relevant result, and next check in the host stage notes. Keep secrets and raw target data private.

[← Prev: hostname](../hostname/01-tool-notes.md) · [↑ Linux post-access](../README.md) · [All tool categories](../../README.md) · [Next: linpeas →](../linpeas/01-tool-notes.md)
