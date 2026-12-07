# socat

[← Prev: rlwrap](../rlwrap/01-tool-notes.md) · [↑ Remote access and shells](../README.md) · [All tool categories](../../README.md) · [Next: xfreerdp →](../xfreerdp/01-tool-notes.md)

Category: remote-access / lab-first

MANPAGE: socat

Manual lookup: `man socat` when available; otherwise `socat -hh`.

Upstream documentation: [http://www.dest-unreach.org/socat/doc/socat.html](http://www.dest-unreach.org/socat/doc/socat.html)

## Examples

```bash
# Check available options.
socat -V
# Use this socket/terminal helper only in the isolated lab workflow described below.
socat -hh | head -n 80
# Local TCP listener for a private lab callback; stop with Ctrl-C.
socat -d -d TCP-LISTEN:"$LPORT",bind="$CALLBACK_IP",reuseaddr,fork STDOUT
# Fetch one lab file over HTTP and preserve it in the private target folder.
cd "$HOSTDIR/05-access/transfer"
# Use the Python standard library for this local conversion/check.
python3 -m http.server 8000 --bind "$CALLBACK_IP"
```

The listener and transfer commands are lab-first examples; verify the current exam guide and target requirement before using any transfer or callback during an exam. Keep the listener bound to the authorized interface and stop it after use. Do not use `socat` to relay traffic around scope limits.

[← Prev: rlwrap](../rlwrap/01-tool-notes.md) · [↑ Remote access and shells](../README.md) · [All tool categories](../../README.md) · [Next: xfreerdp →](../xfreerdp/01-tool-notes.md)
