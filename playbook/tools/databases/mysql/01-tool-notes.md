# mysql

[← Prev: mongosh](../mongosh/01-tool-notes.md) · [↑ Database clients](../README.md) · [All tool categories](../../README.md) · [Next: psql →](../psql/01-tool-notes.md)

Category: databases

MANPAGE: mysql

Manual lookup: man mysql when a local page exists; otherwise use the tool's --help and the upstream link below.

Upstream documentation: [https://dev.mysql.com/doc/refman/8.4/en/mysql.html](https://dev.mysql.com/doc/refman/8.4/en/mysql.html)

Canonical workflow: see [the command index](../../../04-command-index.md) and its stage sheet. Set TARGET, HOSTDIR, and other values from the in-scope host first.

## Common examples

```bash
# Connect to the identified database with one known context; enter secrets only at a prompt.
mysql --host="$TARGET" --user="$USER" --password
```

Record timestamp, exact command, output path, relevant result, and next check in the host stage notes. Keep secrets and raw target data private.

[← Prev: mongosh](../mongosh/01-tool-notes.md) · [↑ Database clients](../README.md) · [All tool categories](../../README.md) · [Next: psql →](../psql/01-tool-notes.md)
