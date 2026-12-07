# Antivirus evasion: course-study boundary

**Previous:** [Active Directory attack map](08-active-directory-attack-map.md) · **Index:** [Attack notes](README.md) · **Next:** [Web attack notes](web/README.md)

Antivirus evasion appears in PEN-200's Body of Knowledge. The topic helps explain how payloads are detected, but the exam guide prohibits automatic exploitation and disallows tool features that perform restricted actions. This playbook therefore gives no ready-to-run evasion payload or obfuscation recipe. Complete the assigned exercise only in the isolated OffSec course lab and check the current guide before considering any exact exam action.

## Contents

- [What to learn](#what-to-learn)
- [How to record the lab](#how-to-record-the-lab)
- [Exam boundary](#exam-boundary)

## What to learn

Use the current course module to understand:

- signature, heuristic, and behavior-based detection at a conceptual level;
- which file, process, or behavior triggered a lab detection;
- how the course exercise measures a change, and whether the result is repeatable;
- the difference between a payload that executes and one that merely avoids a static scan;
- why automated generators and injectors require source/behavior review and may be restricted.

Do not disable protection, hide activity, test against real endpoints, or add persistence. Do not copy a retired walkthrough's evasion step into exam notes without checking the current rules.

## How to record the lab

Record the lab VM/snapshot, OS/build, artifact hash, exact course-provided test, observed detection or execution result, and cleanup. Keep payloads and outputs private. If the exercise changes an artifact, compare hashes and preserve the original sample.

```bash
file "$LAB_ARTIFACT"
sha256sum "$LAB_ARTIFACT"
date -Is
```

## Exam boundary

The [current Exam Guide](https://help.offsec.com/hc/en-us/articles/360040165632-OSCP-Exam-Guide) prohibits automatic exploitation and features that use forbidden or restricted limitations. It does not mean every course evasion workflow is an exam technique. If the exact tool/action is not clearly allowed by the live guide, leave it out of exam use. See [Metasploit/tool boundaries](../05-tool-index.md) and [PEN-200 coverage status](../06-coverage.md#antivirus-evasion).

**Related local examples:** [client-side and AV lesson](../../study/lessons/14-client-av.md), [exploit source review](04-exploit-research.md), and [course topic map](../../study/02-course-map.md).

**Previous:** [Active Directory attack map](08-active-directory-attack-map.md) · **Index:** [Attack notes](README.md) · **Next:** [Web attack notes](web/README.md)
