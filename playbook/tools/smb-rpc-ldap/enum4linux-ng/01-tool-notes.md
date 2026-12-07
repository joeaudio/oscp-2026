# enum4linux-ng

[↑ SMB, RPC, LDAP, SNMP, and NFS](../README.md) · [All tool categories](../../README.md) · [Next: impacket-rpcdump →](../impacket-rpcdump/01-tool-notes.md)

Category: smb-rpc-ldap

MANPAGE: NONE

Manual lookup: no local man page is expected; inspect the installed --help and the upstream documentation below.

Upstream documentation: [https://github.com/cddmp/enum4linux-ng](https://github.com/cddmp/enum4linux-ng)

Canonical workflow: see [the command index](../../../04-command-index.md) and its stage sheet. Set TARGET, HOSTDIR, and other values from the in-scope host first.

## Common examples

```bash
# Check available enumeration modes and output options before using this wrapper.
enum4linux-ng --help
# Target one confirmed host; keep this broad summary scan to an authorized lab unless exam scope/rules permit it.
enum4linux-ng -A "$TARGET" -oA "$HOSTDIR/02-enumeration/smb/enum4linux"
# Prefer a narrower mode when the only question is share visibility.
enum4linux-ng -S "$TARGET"
# Compare anonymous access with one known username; tool syntax varies by release.
enum4linux-ng -u "$USER" "$TARGET"
```

Record timestamp, exact command, output path, relevant result, and next check in the host stage notes. Keep secrets and raw target data private.

[↑ SMB, RPC, LDAP, SNMP, and NFS](../README.md) · [All tool categories](../../README.md) · [Next: ldapsearch →](../ldapsearch/01-tool-notes.md)
