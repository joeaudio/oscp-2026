# nikto

[← Prev: gobuster](../gobuster/01-tool-notes.md) · [↑ Web testing](../README.md) · [All tool categories](../../README.md) · [Next: sqlmap →](../sqlmap/01-tool-notes.md)

Category: web

MANPAGE: nikto

Manual lookup: man nikto when a local page exists; otherwise use the tool's --help and the upstream link below.

Upstream documentation: [https://github.com/sullo/nikto](https://github.com/sullo/nikto)

Canonical workflow: see [the command index](../../../04-command-index.md) and its stage sheet. Set TARGET, HOSTDIR, and other values from the in-scope host first.

## Common examples

```bash
# Run a focused web-server check on the confirmed HTTP service; validate each result.
nikto -host "$URL" -output "$HOSTDIR/02-enumeration/http/nikto.txt"
```

Record timestamp, exact command, output path, relevant result, and next check in the host stage notes. Keep secrets and raw target data private.

[← Prev: gobuster](../gobuster/01-tool-notes.md) · [↑ Web testing](../README.md) · [All tool categories](../../README.md) · [Next: sqlmap →](../sqlmap/01-tool-notes.md)
