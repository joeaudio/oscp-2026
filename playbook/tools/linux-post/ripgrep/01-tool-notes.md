# ripgrep

[← Prev: pspy](../pspy/01-tool-notes.md) · [↑ Linux post-access](../README.md) · [All tool categories](../../README.md) · [Next: sed →](../sed/01-tool-notes.md)

Category: linux-post

MANPAGE: rg

Manual lookup: man rg when installed; otherwise use --help and the upstream documentation.

Upstream documentation: [https://github.com/BurntSushi/ripgrep](https://github.com/BurntSushi/ripgrep)

Use only when its service or local-enumeration context is established. Set placeholders from evidence; record the command, result, and next check in private stage notes.

## Common examples and limits

```bash
# Filter/inspect saved output to answer this question without rescanning.
rg -n 'version|password|user' ./authorized-source
```

[← Prev: pspy](../pspy/01-tool-notes.md) · [↑ Linux post-access](../README.md) · [All tool categories](../../README.md) · [Next: sed →](../sed/01-tool-notes.md)
