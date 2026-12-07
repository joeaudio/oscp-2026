# ldapsearch

[← Prev: impacket-rpcdump](../impacket-rpcdump/01-tool-notes.md) · [↑ SMB, RPC, LDAP, SNMP, and NFS](../README.md) · [All tool categories](../../README.md) · [Next: rpcclient →](../rpcclient/01-tool-notes.md)

Category: smb-rpc-ldap

MANPAGE: ldapsearch

Manual lookup: man ldapsearch when a local page exists; otherwise use the tool's --help and the upstream link below.

Upstream documentation: [https://www.openldap.org/software/man.cgi?query=ldapsearch](https://www.openldap.org/software/man.cgi?query=ldapsearch)

Canonical workflow: see [the command index](../../../04-command-index.md) and its stage sheet. Set TARGET, HOSTDIR, and other values from the in-scope host first.

## Common examples

```bash
# Discover the naming context from RootDSE.
ldapsearch -x -H "ldap://$DC" -s base namingContexts
# Query useful user attributes with one known account.
ldapsearch -x -H "ldap://$DC" -D "$USER@$DOMAIN" -W -b "$BASE_DN" '(objectClass=user)' sAMAccountName memberOf
# Find computer objects and hostnames.
ldapsearch -x -H "ldap://$DC" -D "$USER@$DOMAIN" -W -b "$BASE_DN" '(objectClass=computer)' dNSHostName operatingSystem
# Query a specific account instead of dumping all directory attributes.
ldapsearch -x -H "ldap://$DC" -D "$USER@$DOMAIN" -W -b "$BASE_DN" '(sAMAccountName=KNOWN_USER)' sAMAccountName description memberOf
# Use LDAPS only when observed; certificate trust may need review.
ldapsearch -x -H "ldaps://$DC" -s base namingContexts
```

Start with RootDSE, then query attributes that answer a question. Record the base DN, relationships, hostnames, and denied attributes. `-W` prompts for the password; keep output private.

[← Prev: enum4linux-ng](../enum4linux-ng/01-tool-notes.md) · [↑ SMB, RPC, LDAP, SNMP, and NFS](../README.md) · [All tool categories](../../README.md) · [Next: rpcclient →](../rpcclient/01-tool-notes.md)
