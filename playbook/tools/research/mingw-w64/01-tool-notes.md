# MinGW-w64 cross-compiler

[← Prev: hashid](../hashid/01-tool-notes.md) · [↑ Version and exploit research](../README.md) · [All tool categories](../../README.md) · [Next: python3 →](../python3/01-tool-notes.md)

Category: research / exploit validation

MANPAGE: i686-w64-mingw32-gcc

Manual lookup: use compiler `--help` and the GCC manual; package names and installed triplets vary.

Upstream documentation: [https://www.mingw-w64.org/](https://www.mingw-w64.org/)

## Examples

```bash
# Confirm which cross-compilers are installed.
command -v i686-w64-mingw32-gcc
# Check local package/tool details before relying on this installation.
command -v x86_64-w64-mingw32-gcc
# Compile authorized 32-bit Windows C source.
i686-w64-mingw32-gcc -Wall -O0 ./exploit.c -o ./exploit-x86.exe
# Compile authorized 64-bit Windows C source.
x86_64-w64-mingw32-gcc -Wall -O0 ./exploit.c -o ./exploit-x64.exe
# Verify the resulting PE architecture and hash.
file ./exploit-x86.exe ./exploit-x64.exe
# Record a local checksum for integrity verification.
sha256sum ./exploit-x86.exe ./exploit-x64.exe
```

Use only for a source-based lab task. Verify architecture and dependencies against the target evidence. Do not add a compiler dependency unless the existing Kali/toolbox setup lacks it and the lab requires it.

[← Prev: hashid](../hashid/01-tool-notes.md) · [↑ Version and exploit research](../README.md) · [All tool categories](../../README.md) · [Next: python3 →](../python3/01-tool-notes.md)
