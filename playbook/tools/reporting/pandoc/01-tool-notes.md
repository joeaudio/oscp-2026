# pandoc

[← Prev: md5sum](../md5sum/01-tool-notes.md) · [↑ Evidence and reporting](../README.md) · [All tool categories](../../README.md) · [Next: script →](../script/01-tool-notes.md)

Category: reporting

MANPAGE: pandoc

Manual lookup: man pandoc when a local page exists; otherwise use the tool's --help and the upstream link below.

Upstream documentation: [https://pandoc.org/MANUAL.html](https://pandoc.org/MANUAL.html)

Canonical workflow: see [the command index](../../../04-command-index.md) and its stage sheet. Set TARGET, HOSTDIR, and other values from the in-scope host first.

## Common examples

```bash
# Render the private Markdown report using the repo's tested defaults and style.
bash playbook/scripts/render-report.sh EXAM-LABEL
# Render the local report and inspect the output before submission.
pandoc --defaults=playbook/templates/pandoc.yaml report.md -o report.pdf
```

Record the PDF path and render time in the private exam overview. Inspect the full PDF before packaging; rendering success does not prove report accuracy or completeness.

[← Prev: md5sum](../md5sum/01-tool-notes.md) · [↑ Evidence and reporting](../README.md) · [All tool categories](../../README.md) · [Next: script →](../script/01-tool-notes.md)
