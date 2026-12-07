# Host recipes

![Recipes pixel-art banner](../../docs/assets/banners/playbook-recipes-README.svg)

[← Attack notes](../attacks/README.md) · [↑ Exam playbook](../README.md) · [Home](../../README.md) · [Next: Tool library →](../tools/README.md)

These two recipes join the stages into a repeatable sequence. They use an exam-style private workspace, but target values must come from your current control panel or an authorized practice lab. They do not predict a target's OS, role, services, or vulnerability.

## Contents

1. [Standalone host](01-standalone-host.md)
2. [Active Directory chain](02-active-directory-chain.md)
3. [Create the workspace](#create-the-workspace)

Create the workspace once:

```bash
export EXAM_LABEL='practice-01'
bash playbook/scripts/initialize-exam-workspace.sh "$EXAM_LABEL"
export EXAMDIR="$PWD/work/exams/$EXAM_LABEL"
```

- [Standalone host](01-standalone-host.md)
- [Active Directory chain](02-active-directory-chain.md)

Use the corresponding stage sheet for detailed tool syntax. The recipes are short navigation aids, not a second command catalog. Mark failed checks as `Tried / no result` and continue unless new evidence justifies another test.

[← Attack notes](../attacks/README.md) · [↑ Exam playbook](../README.md) · [Home](../../README.md) · [Next: Tool library →](../tools/README.md)
