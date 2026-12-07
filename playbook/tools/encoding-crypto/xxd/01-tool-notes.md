# xxd

[← Prev: iconv](../iconv/01-tool-notes.md) · [↑ Encoding and cryptography](../README.md) · [All tool categories](../../README.md)

Category: encoding-crypto

MANPAGE: xxd

Manual lookup: `man xxd` when available; otherwise use `xxd -h`.

Upstream documentation: [Vim xxd manual](https://vimhelp.org/xxd.1.html)

## Examples

```bash
# Show byte offsets, hex bytes, and printable ASCII.
xxd -g 1 ./sample.bin | head -n 20
# Limit inspection to the first 64 bytes.
xxd -l 64 -g 1 ./sample.bin
# Decode a plain hex dump.
xxd -r -p ./sample.hex > ./decoded.bin
# Convert a file to a plain hex string.
xxd -p ./sample.bin | tr -d '\n'
```

Keep original and converted files separate. A hex view can reveal signatures and delimiters but does not establish file type by itself.

[← Prev: iconv](../iconv/01-tool-notes.md) · [↑ Encoding and cryptography](../README.md) · [All tool categories](../../README.md)
