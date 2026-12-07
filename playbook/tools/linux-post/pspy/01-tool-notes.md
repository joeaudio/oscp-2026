# pspy

[← Prev: ps](../ps/01-tool-notes.md) · [↑ Linux post-access](../README.md) · [All tool categories](../../README.md) · [Next: ripgrep →](../ripgrep/01-tool-notes.md)

Category: linux-post

MANPAGE: NONE

Manual lookup: executable; check `./pspy64 -h` and upstream README.

Upstream documentation: [https://github.com/DominicBreuker/pspy](https://github.com/DominicBreuker/pspy)

Exam status: not named by the OffSec FAQ. Inspect the exact local binary and current rules before use. Examples are for a private lab; do not download binaries during the exam.

## Examples

```bash
# Identify architecture and inspect help.
file ./pspy64
# Run a reviewed local lab copy and keep output in the private workspace.
./pspy64 -h
# Observe processes/filesystem events at a 1-second interval in a lab.
./pspy64 -pf -i 1000 2>&1 | tee "$HOSTDIR/06-local-enumeration/pspy.txt"
# Search saved output for recurring task/command leads.
rg -n 'cron|/bin/|sh -c|python|backup' "$HOSTDIR/06-local-enumeration/pspy.txt"
```

Stop after a short observation window if nothing new appears. Record the exact scheduled command, owner, and permissions; inspect its script/config before concluding.

[← Prev: ps](../ps/01-tool-notes.md) · [↑ Linux post-access](../README.md) · [All tool categories](../../README.md) · [Next: ripgrep →](../ripgrep/01-tool-notes.md)
