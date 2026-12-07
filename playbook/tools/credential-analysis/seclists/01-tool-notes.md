# seclists

[← Prev: john](../john/01-tool-notes.md) · [↑ Credential analysis](../README.md) · [All tool categories](../../README.md)

Category: credential-analysis

MANPAGE: NONE

Manual lookup: no local man page is expected; inspect the installed --help and the upstream documentation below.

Upstream documentation: [https://github.com/danielmiessler/SecLists](https://github.com/danielmiessler/SecLists)

Canonical workflow: see [the command index](../../../04-command-index.md) and its stage sheet. Set TARGET, HOSTDIR, and other values from the in-scope host first.

## Common examples

```bash
# Confirm the small content-discovery list is installed and readable.
test -r /usr/share/seclists/Discovery/Web-Content/common.txt
# Confirm a moderate offline candidate list is installed; use online only if rules permit.
test -r /usr/share/seclists/Passwords/Common-Credentials/probable-v2_top-12000.txt
# Confirm a short username reference list is installed; names still need evidence.
test -r /usr/share/seclists/Usernames/top-usernames-shortlist.txt
```

Record timestamp, exact command, output path, relevant result, and next check in the host stage notes. Keep secrets and raw target data private.

[← Prev: john](../john/01-tool-notes.md) · [↑ Credential analysis](../README.md) · [All tool categories](../../README.md)
