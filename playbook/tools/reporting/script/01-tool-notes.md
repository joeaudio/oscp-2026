# script

[← Prev: pandoc](../pandoc/01-tool-notes.md) · [↑ Evidence and reporting](../README.md) · [All tool categories](../../README.md) · [Next: timedatectl →](../timedatectl/01-tool-notes.md)

Category: reporting

MANPAGE: script

Manual lookup: man script when a local page exists; otherwise use the tool's --help and the upstream link below.

Upstream documentation: [https://man7.org/linux/man-pages/man1/script.1.html](https://man7.org/linux/man-pages/man1/script.1.html)

Canonical workflow: see [the command index](../../../04-command-index.md) and its stage sheet. Set TARGET, HOSTDIR, and other values from the in-scope host first.

## Common examples

```bash
# Start timestamped terminal output/timing logs in the selected private host folder.
bash playbook/scripts/start-session.sh HOST-LABEL
# Stop the logger with exit or Ctrl-D; the helper prints its output paths.
```

Record timestamp, exact command, output path, relevant result, and next check in the host stage notes. Keep secrets and raw target data private.

[← Prev: pandoc](../pandoc/01-tool-notes.md) · [↑ Evidence and reporting](../README.md) · [All tool categories](../../README.md) · [Next: timedatectl →](../timedatectl/01-tool-notes.md)
