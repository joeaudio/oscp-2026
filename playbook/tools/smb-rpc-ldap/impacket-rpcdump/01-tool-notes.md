# impacket-rpcdump

[← Prev: enum4linux-ng](../enum4linux-ng/01-tool-notes.md) · [↑ SMB, RPC, LDAP, SNMP, and NFS](../README.md) · [All tool categories](../../README.md) · [Next: ldapsearch →](../ldapsearch/01-tool-notes.md)

Category: smb-rpc-ldap

MANPAGE: impacket-rpcdump

Manual lookup: run `impacket-rpcdump -h`; this Kali package may not install a separate man page.

Upstream documentation: [Fortra Impacket rpcdump.py](https://github.com/fortra/impacket/blob/master/examples/rpcdump.py)

Canonical workflow: [RPC service enumeration](../../../stages/02-service-enumeration.md#rpc). Set `TARGET` to one confirmed, in-scope host first.

## What it does

`impacket-rpcdump` queries the RPC endpoint mapper and lists registered interfaces, protocol bindings, and annotations. It helps identify which RPC services a host advertises. It does not validate a vulnerability or grant access.

OffSec's [OSCP+ Exam FAQ](https://help.offsec.com/hc/en-us/articles/4412170923924-OSCP-Exam-FAQ) lists Impacket as an allowed tool family. That does not approve every tool feature; use this read-only query only on an assigned target and follow the current guide.

## Examples

```bash
# Check installed options before using the tool.
impacket-rpcdump -h

# Query the endpoint mapper on its usual TCP/135 port.
impacket-rpcdump "$TARGET"

# If TCP/135 is unavailable but SMB is open, query the endpoint mapper over SMB.
impacket-rpcdump -port 445 "$TARGET"

# If Nmap identified RPC over HTTP and TCP/593 is open, query that endpoint mapper.
impacket-rpcdump -port 593 "$TARGET"

# Keep the result in the private host folder as well as the terminal log.
mkdir -p "$HOSTDIR/02-enumeration/rpc"
impacket-rpcdump "$TARGET" 2>&1 | tee "$HOSTDIR/02-enumeration/rpc/rpcdump-135.txt"
```

Record the target, selected port, timestamp, output path, and notable interface UUIDs/bindings. A denied or empty response is a result; mark it and continue with another observed service. Keep RPC endpoint details in the private host workspace.

[← Prev: enum4linux-ng](../enum4linux-ng/01-tool-notes.md) · [↑ SMB, RPC, LDAP, SNMP, and NFS](../README.md) · [All tool categories](../../README.md) · [Next: ldapsearch →](../ldapsearch/01-tool-notes.md)
