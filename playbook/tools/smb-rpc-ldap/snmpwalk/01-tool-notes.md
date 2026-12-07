# snmpwalk

[← Prev: smbclient](../smbclient/01-tool-notes.md) · [↑ SMB, RPC, LDAP, SNMP, and NFS](../README.md) · [All tool categories](../../README.md)

Category: smb-rpc-ldap

MANPAGE: snmpwalk

Manual lookup: man snmpwalk when a local page exists; otherwise use the tool's --help and the upstream link below.

Upstream documentation: [https://net-snmp.sourceforge.io/docs/man/snmpwalk.html](https://net-snmp.sourceforge.io/docs/man/snmpwalk.html)

Canonical workflow: see [the command index](../../../04-command-index.md) and its stage sheet. Set TARGET, HOSTDIR, and other values from the in-scope host first.

## Common examples

```bash
# Query basic system identity using an observed/confirmed community value.
snmpwalk -v2c -c "$COMMUNITY" "$TARGET" system
# Query the standard system MIB subtree for hostname, description, and uptime.
snmpwalk -v2c -c "$COMMUNITY" "$TARGET" 192.0.2.1.2.1.1
```

Record timestamp, exact command, output path, relevant result, and next check in the host stage notes. Keep secrets and raw target data private.

[← Prev: smbclient](../smbclient/01-tool-notes.md) · [↑ SMB, RPC, LDAP, SNMP, and NFS](../README.md) · [All tool categories](../../README.md)
