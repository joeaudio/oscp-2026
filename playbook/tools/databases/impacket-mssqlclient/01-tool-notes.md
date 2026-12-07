# impacket-mssqlclient

[↑ Database clients](../README.md) · [All tool categories](../../README.md) · [Next: mongosh →](../mongosh/01-tool-notes.md)

Category: databases

MANPAGE: NONE

Manual lookup: no local man page is expected; inspect the installed --help and the upstream documentation below.

Upstream documentation: [https://github.com/fortra/impacket/tree/master/examples](https://github.com/fortra/impacket/tree/master/examples)

Canonical workflow: see [the command index](../../../04-command-index.md) and its stage sheet. Set TARGET, HOSTDIR, and other values from the in-scope host first.

## Common examples

```bash
# Connect to the identified database with one known context; enter secrets only at a prompt.
impacket-mssqlclient -h
# Connect to the identified database with one known context; enter secrets only at a prompt.
impacket-mssqlclient "$DOMAIN/$USER@$TARGET" -windows-auth
# Check local help for prompt behavior before authenticating.
```

Record timestamp, exact command, output path, relevant result, and next check in the host stage notes. Keep secrets and raw target data private.

[↑ Database clients](../README.md) · [All tool categories](../../README.md) · [Next: mongosh →](../mongosh/01-tool-notes.md)
