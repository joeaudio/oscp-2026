# gobuster

[← Prev: ffuf](../ffuf/01-tool-notes.md) · [↑ Web testing](../README.md) · [All tool categories](../../README.md) · [Next: nikto →](../nikto/01-tool-notes.md)

Category: web

MANPAGE: gobuster

Manual lookup: man gobuster when a local page exists; otherwise use the tool's --help and the upstream link below.

Upstream documentation: [https://github.com/OJ/gobuster](https://github.com/OJ/gobuster)

Canonical workflow: see [the command index](../../../04-command-index.md) and its stage sheet. Set TARGET, HOSTDIR, and other values from the in-scope host first.

## Common examples

```bash
# Discover paths on one observed web host with a modest list/rate; inspect hits manually.
gobuster dir -u "$URL" -w /usr/share/seclists/Discovery/Web-Content/common.txt -t 10 -o "$HOSTDIR/02-enumeration/http/gobuster.txt"
# Discover paths on one observed web host with a modest list/rate; inspect hits manually.
gobuster dir -u "$URL" -w /usr/share/seclists/Discovery/Web-Content/raft-small-words.txt -t 5 -o "$HOSTDIR/02-enumeration/http/gobuster-small.txt"
```

Record timestamp, exact command, output path, relevant result, and next check in the host stage notes. Keep secrets and raw target data private.

[← Prev: ffuf](../ffuf/01-tool-notes.md) · [↑ Web testing](../README.md) · [All tool categories](../../README.md) · [Next: nikto →](../nikto/01-tool-notes.md)
