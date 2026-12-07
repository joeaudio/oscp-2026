# redis-cli

[← Prev: psql](../psql/01-tool-notes.md) · [↑ Database clients](../README.md) · [All tool categories](../../README.md)

Category: databases

MANPAGE: redis-cli

Manual lookup: man redis-cli when a local page exists; otherwise use the tool's --help and the upstream link below.

Upstream documentation: [https://redis.io/docs/latest/develop/tools/cli/](https://redis.io/docs/latest/develop/tools/cli/)

Canonical workflow: see [the command index](../../../04-command-index.md) and its stage sheet. Set TARGET, HOSTDIR, and other values from the in-scope host first.

## Common examples

```bash
# Connect to the identified database with one known context; enter secrets only at a prompt.
redis-cli -h "$TARGET" -p "$PORT" PING
# Use only after Redis is identified; do not assume unauthenticated access.
```

Record timestamp, exact command, output path, relevant result, and next check in the host stage notes. Keep secrets and raw target data private.

[← Prev: psql](../psql/01-tool-notes.md) · [↑ Database clients](../README.md) · [All tool categories](../../README.md)
