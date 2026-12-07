# Command index

Commands are grouped by stage in the [cheat sheet index](stages/README.md). Each sheet explains what to record and what result should change your next check. Use `TARGET` for one supplied or explicitly authorized IP. Use `TARGET_SUBNET` only in an isolated authorized practice lab; the OSCP control panel supplies individual exam targets.

For “which tool?”, use [the tool index](05-tool-index.md). For “what do I do next?”, use [the workflow](01-workflow.md) and then the stage sheet below. The per-tool files are searchable from the [tool library](tools/README.md). Attack-specific decision steps are in [attack notes](attacks/README.md).

## Sheets

- [Scope, timestamps, and recon](stages/01-scope-and-recon.md)
- [Service enumeration](stages/02-service-enumeration.md)
- [Web testing](stages/03-web-enumeration-and-testing.md)
- [Linux access and privilege escalation](stages/04-linux-enumeration-and-escalation.md)
- [Windows access and privilege escalation](stages/05-windows-enumeration-and-escalation.md)
- [Active Directory and transitions](stages/06-active-directory-and-transitions.md)
- [Credentials and wordlists](stages/07-credentials-and-wordlists.md)
- [Validation, evidence, and reporting](stages/08-evidence-and-reporting.md)
- [Exploit research and controlled validation](stages/09-exploit-research-and-validation.md)
- [Practice-lab-only automation](scripts/practice-only/README.md)

## Scope and exam use

OffSec says the exam control panel defines target objectives and point values. Use one assigned target per live scan, avoid heavy scans across multiple targets at once, and inspect services manually while longer scans run. A tool not named as an example is not automatically prohibited, but its specific features must not perform restricted actions. If behavior is unclear, skip it until verified against the current guide.

The subnet sweeper, credential reuse helper, candidate-list generator, and other helpers under `scripts/practice-only/` are for authorized isolated labs. They do not replace the manual exam workflow.
