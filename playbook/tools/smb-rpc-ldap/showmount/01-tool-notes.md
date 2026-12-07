# showmount

[← Prev: rpcinfo](../rpcinfo/01-tool-notes.md) · [↑ SMB, RPC, LDAP, SNMP, and NFS](../README.md) · [All tool categories](../../README.md) · [Next: smbclient →](../smbclient/01-tool-notes.md)

Category: smb-rpc-ldap

MANPAGE: showmount

Manual lookup: man showmount when a local page exists; otherwise use the tool's --help and the upstream link below.

Upstream documentation: [https://man7.org/linux/man-pages/man8/showmount.8.html](https://man7.org/linux/man-pages/man8/showmount.8.html)

Canonical workflow: see [the command index](../../../04-command-index.md) and its stage sheet. Set TARGET, HOSTDIR, and other values from the in-scope host first.

## Common examples

```bash
# List NFS exports advertised by the observed host; record export names/access hints.
showmount -e "$TARGET"
```

Record timestamp, exact command, output path, relevant result, and next check in the host stage notes. Keep secrets and raw target data private.

[← Prev: rpcinfo](../rpcinfo/01-tool-notes.md) · [↑ SMB, RPC, LDAP, SNMP, and NFS](../README.md) · [All tool categories](../../README.md) · [Next: smbclient →](../smbclient/01-tool-notes.md)
