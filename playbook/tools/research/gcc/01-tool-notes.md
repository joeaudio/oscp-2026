# gcc

[← Prev: file](../file/01-tool-notes.md) · [↑ Version and exploit research](../README.md) · [All tool categories](../../README.md) · [Next: hashid →](../hashid/01-tool-notes.md)

Category: research / exploit validation

MANPAGE: gcc

Manual lookup: `man gcc` when available; otherwise `gcc --help` and the upstream manual.

Upstream documentation: [https://gcc.gnu.org/onlinedocs/](https://gcc.gnu.org/onlinedocs/)

Compile and inspect only source code you are authorized to use. Read the source, note the origin/license, and change only the minimum required values for the lab target.

## Examples

```bash
# Identify source and local compiler version.
file ./exploit.c
# Check local GCC version when build behavior depends on compiler release.
gcc --version
# Compile a straightforward Linux source file and keep warnings visible.
gcc -Wall -Wextra -O0 ./exploit.c -o ./exploit
# Compile a legacy 32-bit lab proof of concept when 32-bit development libraries exist.
gcc -m32 -Wall -Wextra -O0 ./exploit.c -o ./exploit-32
# Inspect architecture and shared libraries before transferring/running it.
file ./exploit ./exploit-32
# Inspect shared-library dependencies that the target would need.
ldd ./exploit
# Debug a local copy; do not attach to unrelated processes.
# Step through a local authorized PoC to understand its input and failure mode.
gdb -q ./exploit
```

If compilation fails, capture the full error, inspect includes and architecture assumptions, then try one documented fix. Do not suppress warnings blindly or replace a missing dependency with an unverified binary.

[← Prev: file](../file/01-tool-notes.md) · [↑ Version and exploit research](../README.md) · [All tool categories](../../README.md) · [Next: hashid →](../hashid/01-tool-notes.md)
