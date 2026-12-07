# xfreerdp

[← Prev: socat](../socat/01-tool-notes.md) · [↑ Remote access and shells](../README.md) · [All tool categories](../../README.md)

Category: remote-access

MANPAGE: xfreerdp

Manual lookup: man xfreerdp when a local page exists; otherwise use the tool's --help and the upstream link below.

Upstream documentation: [https://github.com/FreeRDP/FreeRDP/wiki/CommandLineInterface](https://github.com/FreeRDP/FreeRDP/wiki/CommandLineInterface)

Canonical workflow: see [the command index](../../../04-command-index.md) and its stage sheet. Set TARGET, HOSTDIR, and other values from the in-scope host first.

## Common examples

```bash
# Connect to this observed service using one supplied/confirmed account.
xfreerdp /v:"$TARGET" /u:"$USER" /cert:ignore
# Enter only one known credential at the interactive prompt.
```

Record timestamp, exact command, output path, relevant result, and next check in the host stage notes. Keep secrets and raw target data private.

[← Prev: socat](../socat/01-tool-notes.md) · [↑ Remote access and shells](../README.md) · [All tool categories](../../README.md)
