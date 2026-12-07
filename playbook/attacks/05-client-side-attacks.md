# Client-side attacks: course-lab workflow

**Previous:** [Exploit research](04-exploit-research.md) · **Index:** [Attack notes](README.md) · **Next:** [Memory-corruption lab](06-memory-corruption-lab.md)

Client-side attacks test a client application or user workflow, not only a listening service. The PEN-200 BOK includes target reconnaissance, client fingerprinting, Office macro concepts, and Windows Library files. Keep every exercise inside the assigned OffSec lab or an isolated VM with a disposable user. Do not send files to real people or devices.

## Contents

- [1. Confirm the lab boundary](#1-confirm-the-lab-boundary)
- [2. Fingerprint the client](#2-fingerprint-the-client)
- [3. Choose the course exercise](#3-choose-the-course-exercise)
- [4. Record the result and clean up](#4-record-the-result-and-clean-up)
- [Exam boundary](#exam-boundary)

## 1. Confirm the lab boundary

Write down the assigned client, user, allowed interaction, and callback path before testing. Use a disposable test account. If the exercise requires a human interaction outside the lab, stop and ask the course instructor; do not involve an unsuspecting user.

Create a private evidence folder and record time and scope:

```bash
date -Is
mkdir -p "$HOSTDIR/04-validation/client-side"
```

## 2. Fingerprint the client

Collect only facts that decide whether the assigned course technique applies. Record OS/build, architecture, Office/browser version, file handling, and relevant security prompts from the lab. A document opening successfully does not prove that a macro ran or that code executed.

On an authorized Windows lab client:

```powershell
Get-Date -Format o
Get-ComputerInfo | Select-Object WindowsProductName,WindowsVersion,OsBuildNumber,OsArchitecture
Get-CimInstance Win32_OperatingSystem | Select-Object Caption,Version,OSArchitecture
```

On Kali, identify a supplied sample without opening it in an application:

```bash
file "$SAMPLE"
sha256sum "$SAMPLE"
strings -n 8 "$SAMPLE" | head -n 40
```

For Office samples, use the course-provided analysis steps and tools. Do not execute unknown macros. Compare the sample hash before and after any permitted lab modification.

## 3. Choose the course exercise

| Course topic | Evidence to collect | Local study reference |
| --- | --- | --- |
| Client reconnaissance/fingerprinting | Client OS, application version, security prompt, user context, and exact lab interaction | [PEN-200 client-side lesson](../../study/lessons/14-client-av.md) |
| Office macro exercise | Original sample hash, macro presence, required user action, execution result, and cleanup | Current OffSec course material and assigned exercise |
| Windows Library file exercise | Library file content, referenced path/URL, client behavior, and what changed after interaction | Current OffSec course material and assigned exercise |
| Browser/client-side web behavior | Captured request/response, browser/DOM behavior, and affected test account | [Web test workflow](web/01-web-test-workflow.md#cross-site-scripting) |

Treat each as a separate hypothesis. Record what the client did and what the server observed. Do not infer execution from a file download, a browser prompt, or a successful response code.

## 4. Record the result and clean up

For each attempt, record the starting client state, action, user interaction, time, observed result, limitations, and cleanup. Preserve only the harmless lab artifact needed to reproduce the exercise. Remove temporary files and revert the VM when instructed.

```text
Hypothesis:
Client and version evidence:
Action and user context:
Observed client result:
Observed server result:
What this proves / does not prove:
Cleanup:
```

## Exam boundary

The BOK describes course learning objectives; it does not mean every client-side action is allowed or appropriate during the exam. Follow the live control-panel scope, proctor rules, and current Exam Guide. Do not contact out-of-scope users/devices, bypass proctor controls, or use an unclear tool feature. See [coverage boundaries](../06-coverage.md#client-side-attacks) and the [exam checklist](../03-checklists.md).

**Related local examples:** [client-side lesson](../../study/lessons/14-client-av.md), [web testing](web/01-web-test-workflow.md), [evidence and report](../stages/08-evidence-and-reporting.md).

**Previous:** [Exploit research](04-exploit-research.md) · **Index:** [Attack notes](README.md) · **Next:** [Memory-corruption lab](06-memory-corruption-lab.md)
