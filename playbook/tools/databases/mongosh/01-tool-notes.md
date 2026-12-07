# mongosh

[← Prev: impacket-mssqlclient](../impacket-mssqlclient/01-tool-notes.md) · [↑ Database clients](../README.md) · [All tool categories](../../README.md) · [Next: mysql →](../mysql/01-tool-notes.md)

Category: databases

MANPAGE: mongosh

Manual lookup: man mongosh when a local page exists; otherwise use the tool's --help and the upstream link below.

Upstream documentation: [https://www.mongodb.com/docs/mongodb-shell/](https://www.mongodb.com/docs/mongodb-shell/)

Canonical workflow: see [the command index](../../../04-command-index.md) and its stage sheet. Set TARGET, HOSTDIR, and other values from the in-scope host first.

## Common examples

```bash
# Connect to the identified database with one known context; enter secrets only at a prompt.
mongosh "mongodb://$TARGET:$PORT"
# Connect only after MongoDB is identified; never embed a password in the URI.
```

Record timestamp, exact command, output path, relevant result, and next check in the host stage notes. Keep secrets and raw target data private.

[← Prev: impacket-mssqlclient](../impacket-mssqlclient/01-tool-notes.md) · [↑ Database clients](../README.md) · [All tool categories](../../README.md) · [Next: mysql →](../mysql/01-tool-notes.md)
