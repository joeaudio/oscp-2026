# base64

[↑ Encoding and cryptography](../README.md) · [All tool categories](../../README.md) · [Next: iconv →](../iconv/01-tool-notes.md)

Category: encoding-crypto

MANPAGE: base64

Manual lookup: `man base64` when available; otherwise use `base64 --help`.

Upstream documentation: [GNU Coreutils base64](https://www.gnu.org/software/coreutils/manual/html_node/base64-invocation.html)

## Examples

```bash
# Encode plain text as Base64 for interpreting an observed encoded value.
printf '%s' 'hello' | base64
# Decode a Base64 string back to the original text.
printf '%s' 'aGVsbG8=' | base64 --decode
# Encode a file into a separate text representation.
base64 ./input.bin > ./input.bin.b64
# Decode it into a separate file so the original is preserved.
base64 --decode ./input.bin.b64 > ./decoded.bin
# Record a local checksum for integrity verification.
sha256sum ./input.bin ./decoded.bin
```

The first command encodes text, the second decodes it, and the file examples round-trip bytes into a separate file. Base64 is not encryption.

[↑ Encoding and cryptography](../README.md) · [All tool categories](../../README.md) · [Next: iconv →](../iconv/01-tool-notes.md)
