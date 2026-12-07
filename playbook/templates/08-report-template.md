--- title: "Penetration Test Report" subtitle: "OSCP Practice Format" author: "[ASSESSOR]" date: "[DATE]" lang: en-US ---

# Assessment details

| Field | Value |
| --- | --- |
| Assessment | [LAB OR AUTHORIZED ASSESSMENT] |
| Testing window | [START — END, TIMEZONE] |
| Scope | [AUTHORIZED HOSTS/RANGES] |
| Starting access | [SUPPLIED ACCESS OR NONE] |
| Limitations | [INTERRUPTIONS OR LIMITATIONS] |

> Replace all bracketed prompts. This report template is generic; verify the > current OffSec report
requirements before an exam submission.

# Executive summary

[In a short, factual paragraph, state the objective, confirmed access, and impact demonstrated. Avoid unsupported conclusions.]

## Results summary

| Host | Address | Confirmed access | Evidence |
| --- | --- | --- | --- |
| [HOST] | [IP] | [IDENTITY/OBJECTIVE] | [FILE] |

# Scope and approach

[Describe the authorized target set, starting information, constraints, and method used.]

## Assessment path

![Assessment phases from scope through proof and reporting.](../assets/workflow.png)

# Methodology

## Reconnaissance and service enumeration

[Record discovery method, scan scope, commands, result interpretation, and service-specific checks.]

## Exploit validation and access

[Explain the evidence behind each tested path, prerequisites, exact action, result, and resulting identity. Include the original exploit URL. If modified, include the modified code and explain changes as required by the current guide.]

# Host findings

## [HOST LABEL] — [ADDRESS]

### Summary

[Confirmed finding and demonstrated impact.]

### Reconnaissance and enumeration

| Port/service | Version or behavior | Evidence | Next check |
| --- | --- | --- | --- |
| [PORT/SERVICE] | [OBSERVATION] | [FILE] | [CHECK] |

### Initial access

[Evidence → hypothesis → validation → exact command/request → result.]

```text
[REDACTED COMMAND AND RELEVANT OUTPUT]
```

### Local enumeration and privilege escalation

[Identity and local context → evidence → preconditions → test → verified result.]

### Proof

[State proof path and required identity. Insert the unaltered screenshot showing proof contents and target IP as required by the current official guide.]

Link each private host screenshot from this master report using a relative path such as `../../../targets/HOST-LABEL/09-proof/screenshots/FILE.png`.

![Required proof screenshot for this host.](../assets/proof-placeholder.png)

## [NEXT HOST LABEL] — [ADDRESS]

[Duplicate the host section for each in-scope target. For AD, document each source identity, confirmed transition, destination host, and evidence.]

# AD chain summary

![Generic AD evidence and transition sequence.](../assets/ad-chain.png)

| Step | Source host/account | Evidence and test | Destination host/account | Evidence file |
| --- | --- | --- | --- | --- |
| 1 | [SOURCE] | [CONFIRMED EVIDENCE] | [DESTINATION] | [FILE] |

# Closeout and limitations

[Summarize objectives achieved, remaining untested areas, cleanup, and limitations. Do not claim success for unverified paths.]
