# rlwrap

[↑ Remote access and shells](../README.md) · [All tool categories](../../README.md) · [Next: socat →](../socat/01-tool-notes.md)

Category: remote-access

MANPAGE: rlwrap

Manual lookup: `man rlwrap` when available; otherwise `rlwrap --help`.

Upstream documentation: [https://github.com/hanslub42/rlwrap](https://github.com/hanslub42/rlwrap)

## Examples

```bash
# Add readline history/editing to a local netcat listener.
rlwrap -cAr nc -lvnp "$LPORT"
# Wrap a local client to make its command line easier to use.
rlwrap sqlsh --help
```

`rlwrap` improves local terminal input; it does not encrypt traffic or make an unstable remote shell fully interactive. For proof, use the exact required interactive-shell path and screenshot rules.

[↑ Remote access and shells](../README.md) · [All tool categories](../../README.md) · [Next: socat →](../socat/01-tool-notes.md)
