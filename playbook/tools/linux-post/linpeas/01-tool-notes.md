# LinPEAS

[← Prev: id](../id/01-tool-notes.md) · [↑ Linux post-access](../README.md) · [All tool categories](../../README.md) · [Next: ps →](../ps/01-tool-notes.md)

Category: linux-post

MANPAGE: NONE

Manual lookup: script; use the `-h` option and upstream documentation for the exact release.

Upstream documentation: [https://github.com/peass-ng/PEASS-ng/tree/master/linPEAS](https://github.com/peass-ng/PEASS-ng/tree/master/linPEAS)

Exam status: not listed by the OffSec FAQ. Use only after checking the exact local copy, its behavior, and current rules. Manual Linux checks in [the Linux sheet](../../../stages/04-linux-enumeration-and-escalation.md) remain the default. Do not download it from a target or the Internet during the exam.

## Private lab examples

```bash
# Identify the local copy and review its help/source before execution.
sha256sum ./linpeas.sh
# Filter/inspect saved output to answer this question without rescanning.
sed -n '1,100p' ./linpeas.sh
# Filter/inspect saved output to answer this question without rescanning.
grep -nE 'curl|wget|nc |bash -c|/dev/tcp|chmod|rm ' ./linpeas.sh | head -n 50
# Run a reviewed copy on a private lab host and save output privately.
bash ./linpeas.sh 2>&1 | tee "$HOSTDIR/06-local-enumeration/linpeas.txt"
# Search saved output for leads; validate each manually.
rg -ni 'sudo|suid|capabilit|cron|writable|version' "$HOSTDIR/06-local-enumeration/linpeas.txt"
```

This collects sensitive system details and may produce false positives. Keep the output private, validate with built-in commands, and reproduce the condition before treating it as a finding.

[← Prev: id](../id/01-tool-notes.md) · [↑ Linux post-access](../README.md) · [All tool categories](../../README.md) · [Next: ps →](../ps/01-tool-notes.md)
