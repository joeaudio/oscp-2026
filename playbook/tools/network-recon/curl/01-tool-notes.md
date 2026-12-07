# curl

[↑ Network reconnaissance](../README.md) · [All tool categories](../../README.md) · [Next: dig →](../dig/01-tool-notes.md)

Category: network-recon

MANPAGE: curl

Manual lookup: man curl when a local page exists; otherwise use the tool's --help and the upstream link below.

Upstream documentation: [https://curl.se/docs/manpage.html](https://curl.se/docs/manpage.html)

Canonical workflow: see [the command index](../../../04-command-index.md) and its stage sheet. Set TARGET, HOSTDIR, and other values from the in-scope host first.

## Common examples

```bash
# Save response headers and body separately for evidence review.
curl -sS -D "$HOSTDIR/02-enumeration/http/headers.txt" -o "$HOSTDIR/02-enumeration/http/index.html" "$URL/"
# Inspect status/headers without downloading the page.
curl -sS -I "$URL/"
# Send one URL-encoded parameter and inspect the response manually.
curl -sS -G -i --data-urlencode 'id=7' "$URL/item.php"
# Follow redirects and print the final status and URL.
curl -sS -L -o /dev/null -w 'status=%{http_code} final=%{url_effective}\n' "$URL/"
# Reach a name-based site at TARGET while retaining the correct Host header.
curl -sS -i --resolve "$DOMAIN:80:$TARGET" "http://$DOMAIN/"
```

Check status, redirects, headers, and body. Redact cookies, authorization headers, and tokens before copying excerpts into notes. Change one input at a time; do not automate parameter attacks.

[↑ Network reconnaissance](../README.md) · [All tool categories](../../README.md) · [Next: dig →](../dig/01-tool-notes.md)
