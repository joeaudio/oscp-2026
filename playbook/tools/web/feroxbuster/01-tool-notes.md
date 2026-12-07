# feroxbuster

[← Prev: dirb](../dirb/01-tool-notes.md) · [↑ Web testing](../README.md) · [All tool categories](../../README.md) · [Next: ffuf →](../ffuf/01-tool-notes.md)

Category: web

MANPAGE: NONE

Manual lookup: use `feroxbuster --help` and the linked documentation.

Upstream documentation: [https://github.com/epi052/feroxbuster](https://github.com/epi052/feroxbuster)

Use only on an observed, in-scope HTTP service. This crawler can make many requests; begin with one host, a small list, low thread count, and a time limit.

## Examples

```bash
# Check release and options.
feroxbuster --version
# Discover paths on one observed web host with a modest list/rate; inspect hits manually.
feroxbuster --help
# Discover paths with a small list, a low request rate, and saved output.
feroxbuster -u "$URL" -w /usr/share/seclists/Discovery/Web-Content/common.txt -t 5 --rate-limit 5 --time-limit 5m --output "$HOSTDIR/02-enumeration/http/ferox.txt"
# Inspect the first results and choose one path for manual follow-up.
sed -n '1,100p' "$HOSTDIR/02-enumeration/http/ferox.txt"
```

Do not enable recursion or large extension lists by default. Confirm interesting paths manually with a browser or `curl`; log the request and response evidence.

[← Prev: dirb](../dirb/01-tool-notes.md) · [↑ Web testing](../README.md) · [All tool categories](../../README.md) · [Next: ffuf →](../ffuf/01-tool-notes.md)
