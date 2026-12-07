# ffuf

[← Prev: feroxbuster](../feroxbuster/01-tool-notes.md) · [↑ Web testing](../README.md) · [All tool categories](../../README.md) · [Next: gobuster →](../gobuster/01-tool-notes.md)

Category: web

MANPAGE: NONE

Manual lookup: use `ffuf -h` and the upstream wiki; there is no standard man page.

Upstream documentation: [https://github.com/ffuf/ffuf/wiki](https://github.com/ffuf/ffuf/wiki)

Use only on an observed, in-scope HTTP service. Content discovery sends requests; keep rates low, start with a small wordlist, and stop when results become noisy.

## Examples

```bash
# Check release and options first.
ffuf -V
# Discover paths on one observed web host with a modest list/rate; inspect hits manually.
ffuf -h
# Find directories on one observed site using a small list and low thread count.
ffuf -u "$URL/FUZZ" -w /usr/share/seclists/Discovery/Web-Content/common.txt -t 5 -of json -o "$HOSTDIR/02-enumeration/http/ffuf-dir.json"
# Check common file extensions under the same site.
ffuf -u "$URL/FUZZ" -w /usr/share/seclists/Discovery/Web-Content/common.txt -e .php,.txt,.bak -t 5 -of json -o "$HOSTDIR/02-enumeration/http/ffuf-ext.json"
# Test a name-based virtual host only if a hostname is supported by evidence.
ffuf -u "http://$TARGET/" -H "Host: VHOST.$DOMAIN" -w /usr/share/seclists/Discovery/DNS/namelist.txt:VHOST -t 3 -of json -o "$HOSTDIR/02-enumeration/http/ffuf-vhosts.json"
```

`FUZZ` marks the position replaced by each list entry. Review status, size, words, and lines to distinguish real results from the site's 404 response. Do not use the tool for password guessing or request-body fuzzing on exam systems.

[← Prev: feroxbuster](../feroxbuster/01-tool-notes.md) · [↑ Web testing](../README.md) · [All tool categories](../../README.md) · [Next: gobuster →](../gobuster/01-tool-notes.md)
