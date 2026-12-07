# whatweb

[← Prev: sqlmap](../sqlmap/01-tool-notes.md) · [↑ Web testing](../README.md) · [All tool categories](../../README.md)

Category: web

MANPAGE: whatweb

Manual lookup: man whatweb when a local page exists; otherwise use the tool's --help and the upstream link below.

Upstream documentation: [https://github.com/urbanadventurer/WhatWeb](https://github.com/urbanadventurer/WhatWeb)

Canonical workflow: see [the command index](../../../04-command-index.md) and its stage sheet. Set TARGET, HOSTDIR, and other values from the in-scope host first.

## Common examples

```bash
# Fingerprint visible web technologies as leads; verify versions independently.
whatweb "$URL"
# Fingerprint visible web technologies as leads; verify versions independently.
whatweb --version
```

Record timestamp, exact command, output path, relevant result, and next check in the host stage notes. Keep secrets and raw target data private.

[← Prev: sqlmap](../sqlmap/01-tool-notes.md) · [↑ Web testing](../README.md) · [All tool categories](../../README.md)
