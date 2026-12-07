# dirb

[← Prev: burp-community](../burp-community/01-tool-notes.md) · [↑ Web testing](../README.md) · [All tool categories](../../README.md) · [Next: feroxbuster →](../feroxbuster/01-tool-notes.md)

Category: web

MANPAGE: dirb

Manual lookup: man dirb when a local page exists; otherwise use the tool's --help and the upstream link below.

Upstream documentation: [https://dirb.sourceforge.net/](https://dirb.sourceforge.net/)

Canonical workflow: see [the command index](../../../04-command-index.md) and its stage sheet. Set TARGET, HOSTDIR, and other values from the in-scope host first.

## Common examples

```bash
# Discover paths on one observed web host with a modest list/rate; inspect hits manually.
dirb "$URL" /usr/share/seclists/Discovery/Web-Content/common.txt -o "$HOSTDIR/02-enumeration/http/dirb.txt"
```

Record timestamp, exact command, output path, relevant result, and next check in the host stage notes. Keep secrets and raw target data private.

[← Prev: burp-community](../burp-community/01-tool-notes.md) · [↑ Web testing](../README.md) · [All tool categories](../../README.md) · [Next: feroxbuster →](../feroxbuster/01-tool-notes.md)
