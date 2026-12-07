# Impacket psexec

[← Prev: impacket-GetUserSPNs](../impacket-GetUserSPNs/01-tool-notes.md) · [↑ Active Directory](../README.md) · [All tool categories](../../README.md) · [Next: impacket-secretsdump →](../impacket-secretsdump/01-tool-notes.md)

Category: ad / remote execution

MANPAGE: NONE

Manual lookup: `impacket-psexec -h`.

Upstream documentation: [Fortra Impacket](https://github.com/fortra/impacket); local source: the installed `psexec.py` package entry point.

Canonical workflow: [AD stage sheet](../../../stages/06-active-directory-and-transitions.md). Use only one assigned target when evidence supports administrative SMB access.

## Common examples

```bash
# Check installed syntax and note that psexec uses a service-based execution method.
impacket-psexec -h
# Request an interactive shell on one assigned host; omitted password prompts locally.
impacket-psexec "$DOMAIN/$USER@$TARGET"
# Run a short identity check on that same authorized host.
impacket-psexec "$DOMAIN/$USER@$TARGET" 'whoami /all'
```

PsExec-style access is useful when SMB is open and the account has the remote administrative rights required to create/start a service. It can change target state while creating a temporary service and transferring its helper. Prefer WMI or WinRM when those are confirmed and sufficient. Use psexec only when the objective/evidence supports it and the live guide permits the exact action. Record service/file artifacts and verify what the tool cleaned up; do not remove unrelated target data.

[← Prev: impacket-GetUserSPNs](../impacket-GetUserSPNs/01-tool-notes.md) · [↑ Active Directory](../README.md) · [All tool categories](../../README.md) · [Next: impacket-secretsdump →](../impacket-secretsdump/01-tool-notes.md)
