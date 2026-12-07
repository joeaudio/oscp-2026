# Encoding, character sets, and crypto triage

**Previous:** [Shells and transfers](02-shells-and-transfers.md) · **Index:** [Attack notes](README.md) · **Next:** [Exploit research](04-exploit-research.md)

Use these to interpret an observed value or file during an authorized lab/exam task. Encoding is reversible representation; encryption requires a key; hashing is one-way. Do not treat a decoded string as a credential until evidence supports that interpretation. Keep secrets in private notes.

## Identify bytes before converting

```bash
# Identify likely file type, then inspect a small hex/ASCII sample.
file ./sample.bin
xxd -l 64 -g 1 ./sample.bin
# Inspect printable strings without dumping a whole file.
strings -a -n 6 ./sample.bin | head -n 50
# Record a stable hash before/after conversion.
sha256sum ./sample.bin
```

## Base64

```bash
# Text to Base64, without an unwanted input newline.
printf '%s' 'admin:example' | base64
# Base64 to text.
printf '%s' 'YWRtaW46ZXhhbXBsZQ==' | base64 -d
# File to Base64 and back into a separate file.
base64 ./sample.bin > ./sample.bin.b64
base64 -d ./sample.bin.b64 > ./sample-decoded.bin
sha256sum ./sample.bin ./sample-decoded.bin
```

Base64 is an encoding, not encryption. Do not use it to hide credentials.

## URL encoding and decoding

```bash
# Encode a query parameter with Python's standard library.
python3 -c 'from urllib.parse import quote; print(quote("admin user/&", safe=""))'
# Decode a percent-encoded string once.
python3 -c 'from urllib.parse import unquote; print(unquote("admin%20user%2F%26"))'
# See how curl encodes one value in an HTTP request.
curl -sS -G --data-urlencode 'search=admin user/&' "$URL/search"
```

Double-encoding changes `%` into `%25`; test only when observed application behavior supports that hypothesis. Compare one encoding at a time and record the response difference.

## Hex, decimal, ASCII, and Unicode

```bash
# ASCII/UTF-8 text to hexadecimal bytes.
printf '%s' 'OSCP' | xxd -p
# Hex bytes back to text.
printf '%s' '4f534350' | xxd -r -p
# One byte represented as decimal, hex, and character.
python3 -c 'n=0x41; print(f"decimal={n} hex=0x{n:02x} ascii={chr(n)}")'
# Decimal code point to Unicode character.
python3 -c 'print(chr(9731))'
# Unicode character to decimal code point and UTF-8 bytes.
python3 -c 's="☃"; print([ord(c) for c in s]); print(s.encode("utf-8").hex())'
# Display a string as Unicode escape sequences.
python3 -c 'print("café".encode("unicode_escape").decode("ascii"))'
# Convert UTF-16LE text to UTF-8 when evidence indicates that source encoding.
iconv -f UTF-16LE -t UTF-8 ./sample-utf16.txt > ./sample-utf8.txt
```

ASCII covers only a small range of byte values; Unicode characters may use several UTF-8 bytes. Decimal code points are not the same thing as decimal-encoded bytes. Preserve the original and record the exact conversion command.

## Hash and encryption triage

```bash
# Get candidate hash types from shape only; confirm with application context.
hashid "$HASH"
# Hash a local file to check whether it changed during transfer.
sha256sum ./sample.bin
# Inspect a certificate and negotiated protocol on an observed TLS service.
openssl s_client -connect "$TARGET:443" -servername "$DOMAIN" -showcerts </dev/null
# Calculate a digest for a local file.
openssl dgst -sha256 ./sample.bin
# Inspect available local digest and cipher names.
openssl list -digest-algorithms
openssl list -cipher-algorithms | head -n 40
```

For a known in-scope unsalted hash, use [passwords and hashes](01-passwords-and-hashes.md). The optional direct lookup sends the hash to a third-party site; do not submit private or reusable values without deciding that disclosure is acceptable. Never use a search engine or AI as a second-order lookup.

**Previous:** [Shells and transfers](02-shells-and-transfers.md) · **Index:** [Attack notes](README.md) · **Next:** [Exploit research](04-exploit-research.md)
