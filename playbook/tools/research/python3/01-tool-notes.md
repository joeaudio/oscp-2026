# python3

[← Prev: mingw-w64](../mingw-w64/01-tool-notes.md) · [↑ Version and exploit research](../README.md) · [All tool categories](../../README.md) · [Next: searchsploit →](../searchsploit/01-tool-notes.md)

Category: research

MANPAGE: python3

Manual lookup: man python3 when a local page exists; otherwise use the tool's --help and the upstream link below.

Upstream documentation: [https://docs.python.org/3/](https://docs.python.org/3/)

Canonical workflow: see [the command index](../../../04-command-index.md) and its stage sheet. Set TARGET, HOSTDIR, and other values from the in-scope host first.

## Common examples

```bash
# Use the Python standard library for this local conversion/check.
python3 -m py_compile candidate.py
# Use the Python standard library for this local conversion/check.
python3 playbook/scripts/practice-only/make-wordlist.py LAB-HOST-LABEL
```

Record timestamp, exact command, output path, relevant result, and next check in the host stage notes. Keep secrets and raw target data private.

[← Prev: mingw-w64](../mingw-w64/01-tool-notes.md) · [↑ Version and exploit research](../README.md) · [All tool categories](../../README.md) · [Next: searchsploit →](../searchsploit/01-tool-notes.md)
