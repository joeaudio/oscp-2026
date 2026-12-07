# Impacket secretsdump

[← Prev: impacket-psexec](../impacket-psexec/01-tool-notes.md) · [↑ Active Directory](../README.md) · [All tool categories](../../README.md) · [Next: impacket-smbclient →](../impacket-smbclient/01-tool-notes.md)

Category: ad / credential analysis

MANPAGE: NONE

Manual lookup: `impacket-secretsdump -h`.

Upstream documentation: [Fortra Impacket](https://github.com/fortra/impacket); local source: the installed `secretsdump.py` package entry point.

Canonical workflow: [AD stage sheet](../../../stages/06-active-directory-and-transitions.md). This is not routine enumeration; use only when a confirmed objective and account rights justify credential extraction.

## Common examples

```bash
# Review supported extraction modes and narrow-output options.
impacket-secretsdump -h
# Request only one named domain account through DRSUAPI, if this identity has confirmed replication rights.
umask 077
impacket-secretsdump -just-dc-user "$USER" -outputfile \
  "$HOSTDIR/02-enumeration/credentials/dc-user" "$DOMAIN/$USER@$DC"
```

The command can expose password hashes and other sensitive credential material. It is useful only when the account has the required directory replication rights and the task requires those credentials. It does not grant rights by itself. Do not run a domain-wide dump as a default check. Stop the general terminal transcript first; protect every output file with private permissions and keep it out of Git, screenshots, and the report unless the objective requires a minimal redacted reference.

[← Prev: impacket-psexec](../impacket-psexec/01-tool-notes.md) · [↑ Active Directory](../README.md) · [All tool categories](../../README.md) · [Next: impacket-smbclient →](../impacket-smbclient/01-tool-notes.md)
