# rpcclient

[← Prev: ldapsearch](../ldapsearch/01-tool-notes.md) · [↑ SMB, RPC, LDAP, SNMP, and NFS](../README.md) · [All tool categories](../../README.md) · [Next: rpcinfo →](../rpcinfo/01-tool-notes.md)

Category: smb-rpc-ldap

MANPAGE: rpcclient

Manual lookup: man rpcclient when a local page exists; otherwise use the tool's --help and the upstream link below.

Upstream documentation: [https://www.samba.org/samba/docs/current/man-html/rpcclient.1.html](https://www.samba.org/samba/docs/current/man-html/rpcclient.1.html)

Canonical workflow: see [the command index](../../../04-command-index.md) and its stage sheet. Set TARGET, HOSTDIR, and other values from the in-scope host first.

## Common examples

```bash
# Test anonymous server metadata.
rpcclient -N -U '' "$TARGET" -c 'srvinfo'
# Check whether domain metadata is exposed.
rpcclient -N -U '' "$TARGET" -c 'querydominfo'
# These may be denied; record the result and move on if so.
rpcclient -N -U '' "$TARGET" -c 'enumdomusers'
# Ask RPC for group names to guide a focused directory query.
rpcclient -N -U '' "$TARGET" -c 'enumdomgroups'
# With a known account, -U prompts for its password.
rpcclient -U "$DOMAIN/$USER" "$TARGET" -c 'getusername; querydominfo'
```

Record whether anonymous calls succeed, returned domain/workgroup names, and any account/group names in private notes. If anonymous access is denied, move to another service or retry only with a known credential.

[← Prev: ldapsearch](../ldapsearch/01-tool-notes.md) · [↑ SMB, RPC, LDAP, SNMP, and NFS](../README.md) · [All tool categories](../../README.md) · [Next: rpcinfo →](../rpcinfo/01-tool-notes.md)
