# tee

[← Prev: systemctl](../systemctl/01-tool-notes.md) · [↑ Linux post-access](../README.md) · [All tool categories](../../README.md) · [Next: uname →](../uname/01-tool-notes.md)

Category: linux-post

MANPAGE: tee

Manual lookup: man tee when installed; otherwise use --help and the upstream documentation.

Upstream documentation: [https://man7.org/linux/man-pages/man1/tee.1.html](https://man7.org/linux/man-pages/man1/tee.1.html)

Use only when its service or local-enumeration context is established. Set placeholders from evidence; record the command, result, and next check in private stage notes.

## Common examples and limits

```bash
# Record or verify local time for evidence timestamps.
date -Is | tee -a "$HOSTDIR/00-scope/timing.log"
```

[← Prev: systemctl](../systemctl/01-tool-notes.md) · [↑ Linux post-access](../README.md) · [All tool categories](../../README.md) · [Next: uname →](../uname/01-tool-notes.md)
