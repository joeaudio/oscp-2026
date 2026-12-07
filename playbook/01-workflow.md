# Repeatable host workflow

Use this loop for each host. Work only on addresses assigned by the current control panel.

```mermaid
flowchart LR
  S["S · Scope & readiness"] --> R["R · Recon"] --> E["E · Service enumeration"]
  E --> V["V · Validate a lead"] --> A["A · Initial access"]
  A --> L["L · Local enumeration"] --> P["P · Privilege or movement"]
  P --> Q["Q · Proof"] --> D["D · Document and checkpoint"]
  D -. "new evidence" .-> E
  D -. "park and return" .-> R
  classDef scope fill:#eef2f6,stroke:#344054,color:#101828,stroke-width:2px;
  classDef recon fill:#d8f3f0,stroke:#087e8b,color:#102a2a,stroke-width:2px;
  classDef enum fill:#e3effa,stroke:#2f6690,color:#102a43,stroke-width:2px;
  classDef validate fill:#fff1d6,stroke:#b26a00,color:#402400,stroke-width:2px;
  classDef access fill:#f0e9fb,stroke:#6941a5,color:#27144a,stroke-width:2px;
  classDef privilege fill:#ffeadb,stroke:#b54708,color:#431c07,stroke-width:2px;
  classDef proof fill:#e4f3e9,stroke:#24734d,color:#123222,stroke-width:2px;
  class S scope; class R recon; class E enum;
  class V validate; class A access; class L enum;
  class P privilege; class Q proof; class D scope;
```

The companion graphic in `assets/workflow.png` is used in the PDF report. The Mermaid source above is the editable version for Obsidian/GitHub.

## 1. Scope and setup — `S`

Confirm target identity and scope in the control panel. Create the private folder and start the output-only terminal log. Record the next checkpoint. Do not use target addresses from old practice notes.

## 2. Recon — `R`

Run the initial in-scope scan and save its raw results. Record open ports, service hints, host state, and anything uncertain. Verify all TCP ports before closing recon; a scan result is a lead, not proof of vulnerability.

## 3. Service enumeration — `E`

For each open service, identify its software/version, anonymous access, and observable behavior. Ask what evidence would distinguish likely explanations. Follow only services actually found.

## 4. Validate one lead — `V`

Write a short hypothesis, its evidence, and a low-impact test. Check version, configuration, and preconditions. Mark `Confirmed` only after reproducing the behavior. Otherwise record the result and test another lead.

## 5. Initial access — `A`

Use the validated path and save the exact command and relevant output. Record the resulting identity, host, address, and shell type. Keep credentials out of public notes and command arguments where possible.

## 6. Local enumeration — `L`

Re-enumerate from the new identity. Check groups/privileges, files, processes, services, scheduled tasks, and network context. On a new AD host, re-check which credentials work and why.

## 7. Privilege escalation or movement — `P`

Test one evidence-backed path at a time and record the source and destination for movement. After success, verify the identity in the interactive shell and update the target board.

## 8. Proof and documentation — `Q` / `D`

Follow current proof instructions exactly. Capture each required proof value with its target IP in one unaltered screenshot. Record proof submission status, then write the host narrative while the steps are fresh.

## When you get stuck: exact reset loop

Do not repeat a failed command without a new reason. Use this short loop and write each outcome in the current stage `notes.md`:

1. **Mark the lead.** Record the exact command, time, relevant output path, result, and status: `Untested`, `Tried / no result`, `Confirmed`, or `Blocked`.
2. **Check inputs and scope.** Recheck the target address, route, port, hostname, domain, account source, and wordlist path. Stop if any value is uncertain.
3. **Read the response.** Separate connection failure, access denied, empty result, version mismatch, and tool error; these mean different things.
4. **Ask one next question.** What single observation would distinguish the remaining explanations? Choose one narrow manual check from the matching service sheet.
5. **Check prerequisites.** Compare version, configuration, permissions, account context, and network position against the source. Do not run a PoC just because its name matches.
6. **Use the repo notes.** Check the current host’s stage notes and the relevant [command sheet](04-command-index.md) and [course map](../study/02-course-map.md). Follow their upstream links as needed. During the exam, do not use an AI assistant or ask another person for help.
7. **Time-box the lead.** If the next check gives no new evidence, park it with a resume condition, update the target board/checkpoint, and move to another in-scope service or host.
8. **Return only on a trigger.** Resume when new evidence changes the hypothesis, prerequisites, access, or available time. Do not repeat the same failed check.

The full checklist and per-host pages are under `stages/`. Each `work/targets/HOST-LABEL/` folder has one `notes.md` for each stage.

## AD chain record

```mermaid
flowchart LR
  C["S · Supplied access"] --> D["R · Identify domain and hosts"] --> H1["E · Host 1 evidence"]
  H1 --> T1["V · Validate one transition"] --> H2["A · Host 2 access"]
  H2 --> T2["V · Record next transition"] --> H3["P · Host 3 objective"] --> Q["Q · Proof and report"]
  classDef scope fill:#eef2f6,stroke:#344054,color:#101828,stroke-width:2px;
  classDef recon fill:#d8f3f0,stroke:#087e8b,color:#102a2a,stroke-width:2px;
  classDef enum fill:#e3effa,stroke:#2f6690,color:#102a43,stroke-width:2px;
  classDef validate fill:#fff1d6,stroke:#b26a00,color:#402400,stroke-width:2px;
  classDef access fill:#f0e9fb,stroke:#6941a5,color:#27144a,stroke-width:2px;
  classDef privilege fill:#ffeadb,stroke:#b54708,color:#431c07,stroke-width:2px;
  classDef proof fill:#e4f3e9,stroke:#24734d,color:#123222,stroke-width:2px;
  class C scope; class D recon; class H1 enum; class T1 validate;
  class H2 access; class T2 validate; class H3 privilege; class Q proof;
```

For every transition, capture: `source → evidence → service → destination → result`. Record host/account names at both ends and verify the result. Use the supplied initial credentials only within scope. Never infer that a credential works elsewhere.
