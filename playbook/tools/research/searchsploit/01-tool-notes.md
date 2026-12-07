# searchsploit

[← Prev: python3](../python3/01-tool-notes.md) · [↑ Version and exploit research](../README.md) · [All tool categories](../../README.md) · [Next: sha256sum →](../sha256sum/01-tool-notes.md)

Category: research

MANPAGE: NONE

Manual lookup: no local man page is expected; inspect the installed --help and the upstream documentation below.

Upstream documentation: [https://www.exploit-db.com/searchsploit](https://www.exploit-db.com/searchsploit)

Canonical workflow: see [the command index](../../../04-command-index.md) and its stage sheet. Set TARGET, HOSTDIR, and other values from the in-scope host first.

## Common examples

```bash
# Search the local Exploit-DB index for an exact observed product/version string.
searchsploit 'PRODUCT VERSION'
# Display candidate source locally for prerequisite/code review; do not run a match blindly.
searchsploit -x EDB-ID
# Read source and verify preconditions before execution.
```

Record timestamp, exact command, output path, relevant result, and next check in the host stage notes. Keep secrets and raw target data private.

[← Prev: python3](../python3/01-tool-notes.md) · [↑ Version and exploit research](../README.md) · [All tool categories](../../README.md) · [Next: sha256sum →](../sha256sum/01-tool-notes.md)
