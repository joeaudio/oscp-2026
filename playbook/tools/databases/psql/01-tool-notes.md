# psql

[← Prev: mysql](../mysql/01-tool-notes.md) · [↑ Database clients](../README.md) · [All tool categories](../../README.md) · [Next: redis-cli →](../redis-cli/01-tool-notes.md)

Category: databases

MANPAGE: psql

Manual lookup: man psql when a local page exists; otherwise use the tool's --help and the upstream link below.

Upstream documentation: [https://www.postgresql.org/docs/current/app-psql.html](https://www.postgresql.org/docs/current/app-psql.html)

Canonical workflow: see [the command index](../../../04-command-index.md) and its stage sheet. Set TARGET, HOSTDIR, and other values from the in-scope host first.

## Common examples

```bash
# Connect to the identified database with one known context; enter secrets only at a prompt.
psql --host="$TARGET" --username="$USER" --password
```

Record timestamp, exact command, output path, relevant result, and next check in the host stage notes. Keep secrets and raw target data private.

[← Prev: mysql](../mysql/01-tool-notes.md) · [↑ Database clients](../README.md) · [All tool categories](../../README.md) · [Next: redis-cli →](../redis-cli/01-tool-notes.md)
