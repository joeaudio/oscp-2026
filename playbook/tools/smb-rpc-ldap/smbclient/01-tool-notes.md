# smbclient

[← Prev: showmount](../showmount/01-tool-notes.md) · [↑ SMB, RPC, LDAP, SNMP, and NFS](../README.md) · [All tool categories](../../README.md) · [Next: snmpwalk →](../snmpwalk/01-tool-notes.md)

Category: smb-rpc-ldap

MANPAGE: smbclient

Manual lookup: man smbclient when a local page exists; otherwise use the tool's --help and the upstream link below.

Upstream documentation: [https://www.samba.org/samba/docs/current/man-html/smbclient.1.html](https://www.samba.org/samba/docs/current/man-html/smbclient.1.html)

Canonical workflow: see [the command index](../../../04-command-index.md) and its stage sheet. Set TARGET, HOSTDIR, and other values from the in-scope host first.

## Common examples

```bash
# List shares without credentials to test guest/null access.
smbclient -N -L "//$TARGET"
# Connect to one discovered share and list its contents.
smbclient -N "//$TARGET/$SHARE" -c 'ls'
# Supply one known username; smbclient prompts for the password.
smbclient -L "//$TARGET" -U "$DOMAIN/$USER" -W "$DOMAIN"
# Get a specific, relevant file in the private evidence directory.
smbclient "//$TARGET/$SHARE" -U "$DOMAIN/$USER" -W "$DOMAIN" -c "get notes.txt $HOSTDIR/02-enumeration/smb/notes.txt"
```

Record share names, access result, filenames, and why a downloaded file matters. Avoid copying entire shares unless scope, objective, and time justify it.

[← Prev: showmount](../showmount/01-tool-notes.md) · [↑ SMB, RPC, LDAP, SNMP, and NFS](../README.md) · [All tool categories](../../README.md) · [Next: snmpwalk →](../snmpwalk/01-tool-notes.md)
