# rpcinfo

[← Prev: rpcclient](../rpcclient/01-tool-notes.md) · [↑ SMB, RPC, LDAP, SNMP, and NFS](../README.md) · [All tool categories](../../README.md) · [Next: showmount →](../showmount/01-tool-notes.md)

Category: smb-rpc-ldap

MANPAGE: rpcinfo

Manual lookup: man rpcinfo when a local page exists; otherwise use the tool's --help and the upstream link below.

Upstream documentation: [https://man7.org/linux/man-pages/man8/rpcinfo.8.html](https://man7.org/linux/man-pages/man8/rpcinfo.8.html)

Canonical workflow: see [the command index](../../../04-command-index.md) and its stage sheet. Set TARGET, HOSTDIR, and other values from the in-scope host first.

## Common examples

```bash
# List RPC programs registered on this host; use results to select an NFS/RPC follow-up.
rpcinfo -p "$TARGET"
```

Record timestamp, exact command, output path, relevant result, and next check in the host stage notes. Keep secrets and raw target data private.

[← Prev: rpcclient](../rpcclient/01-tool-notes.md) · [↑ SMB, RPC, LDAP, SNMP, and NFS](../README.md) · [All tool categories](../../README.md) · [Next: showmount →](../showmount/01-tool-notes.md)
