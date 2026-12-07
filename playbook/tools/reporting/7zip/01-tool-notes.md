# 7zip

[↑ Evidence and reporting](../README.md) · [All tool categories](../../README.md) · [Next: date →](../date/01-tool-notes.md)

Category: reporting

MANPAGE: 7z

Manual lookup: man 7z when a local page exists; otherwise use the tool's --help and the upstream link below.

Upstream documentation: [https://7-zip.org/](https://7-zip.org/)

Canonical workflow: see [the command index](../../../04-command-index.md) and its stage sheet. Set TARGET, HOSTDIR, and other values from the in-scope host first.

## Common examples

```bash
# Name, package, and checksum the reviewed PDF using the local report helper.
bash playbook/scripts/package-report.sh EXAM-LABEL
# Verify the archive structure before submission.
7z t OSCP-OS-XXXXX-Exam-Report.7z
```

Record the archive path, size, and locally computed MD5 in the private exam overview. Compare the MD5 with the upload portal value. Keep OSID and report data private.

[↑ Evidence and reporting](../README.md) · [All tool categories](../../README.md) · [Next: date →](../date/01-tool-notes.md)
