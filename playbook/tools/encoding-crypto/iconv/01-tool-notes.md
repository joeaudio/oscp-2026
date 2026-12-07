# iconv

[← Prev: base64](../base64/01-tool-notes.md) · [↑ Encoding and cryptography](../README.md) · [All tool categories](../../README.md) · [Next: xxd →](../xxd/01-tool-notes.md)

Category: encoding-crypto

MANPAGE: iconv

Manual lookup: `man iconv` when available; otherwise use `iconv --help`.

Upstream documentation: [GNU libc character set conversion](https://www.gnu.org/software/libc/manual/html_node/Character-Set-Handling.html)

## Examples

```bash
# List encodings supported by the local build.
iconv -l | head -n 30
# Convert known Windows-1252 text to UTF-8.
iconv -f WINDOWS-1252 -t UTF-8 ./input.txt > ./input-utf8.txt
# Validate whether a file is valid UTF-8 without changing it.
iconv -f UTF-8 -t UTF-8 ./input.txt >/dev/null
# Convert UTF-16 little-endian text to UTF-8.
iconv -f UTF-16LE -t UTF-8 ./input-utf16.txt > ./input-utf8.txt
```

Do not guess the source encoding from appearance alone; inspect a sample and preserve the original bytes.

[← Prev: base64](../base64/01-tool-notes.md) · [↑ Encoding and cryptography](../README.md) · [All tool categories](../../README.md) · [Next: xxd →](../xxd/01-tool-notes.md)
