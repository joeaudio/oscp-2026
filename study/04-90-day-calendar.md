# 90-day calendar and daily command drills

## Contents

- [How to use the calendar](#how-to-use-the-calendar)
- [Week 1: reporting, information gathering, scanning](#week-1-days-1-7-reporting-information-gathering-scanning)
- [Week 2: web application attacks](#week-2-days-8-14-web-application-attacks)
- [Week 3: SQL injection and client-side attacks](#week-3-days-15-21-SQL-injection-and-client-side-attacks)
- [Week 4: exploit research and fixing](#week-4-days-22-28-exploit-research-and-fixing)
- [Week 5: password attacks and AV concepts](#week-5-days-29-35-password-attacks-and-AV-concepts)
- [Week 6: Linux and Windows privilege escalation](#week-6-days-36-42-Linux-and-Windows-privilege-escalation)
- [Week 7: port forwarding and tunneling](#week-7-days-43-49-port-forwarding-and-tunneling)
- [Week 8: advanced tunneling and Metasploit](#week-8-days-50-56-advanced-tunneling-and-Metasploit)
- [Week 9: AD enumeration and authentication](#week-9-days-57-63-AD-enumeration-and-authentication)
- [Week 10: AD lateral movement and post-exploitation](#week-10-days-64-70-AD-lateral-movement-and-post-exploitation)
- [Week 11: assembling the pieces](#week-11-days-71-77-assembling-the-pieces)
- [Week 12: timed OSCP-grade challenge](#week-12-days-78-84-timed-OSCP-grade-challenge)
- [Days 85–90: catch-up and taper](#days-85-90-catch-up-and-taper)
- [Progress commands](#progress-commands)
- [Video and command safety](#video-and-command-safety)

## How to use the calendar

This is a suggested 90-day plan built around OffSec’s current 12-week PEN-200 Learning Plan. Daily hours are adjustable recommendations, not exam rules. Complete the assigned course material and lab first, then use local notes and optional IppSec examples to review a gap. Keep the sequence as a progress measure if your calendar shifts.

Every day has a checkbox, reading link, objective, key skills to demonstrate, one scoped command drill, a related IppSec segment, and five multiple-choice questions. The quiz grows from command selection to interpretation, troubleshooting, and an integrated challenge. Attempt the course exercise before opening a walkthrough or the [answer key](06-quiz-answers.md).

Run `start`, `complete`, and `report` using the commands at the bottom. The tracker stores private notes and progress below Git-ignored `work/study-progress/`; the report counts activity files and timestamps but never reads their contents.

All commands use placeholders and are for a single assigned host/service in an authorized course or isolated practice lab. Do not substitute public systems or widen scope. Keep credentials, hashes, flags, and real exam data out of the public repository.

## Week 1 (Days 1-7): reporting, information gathering, scanning

OffSec estimates about **20 hours** this week. Focus: workflow, evidence, scope, and careful service discovery. These estimates can vary; use the official course plan and current exam guide as authoritative.

### Day 01

**Course workflow and report-ready notes**

- [ ] **Day 01 — Course workflow and report-ready notes** — **3 h**
- **Do:** Complete the assigned course lesson and lab exercise for **Course workflow and report-ready notes**. Record scope, timestamp, command, relevant output, interpretation, tested leads, and next action in a private host note.
- **Read:** [workflow](lessons/01-workflow.md), [enumeration](lessons/02-enumeration.md), and [recon notes](../playbook/stages/01-scope-and-recon.md).
- **Objective:** Create a private host note that preserves scope, time, evidence, status, and next action.
- **Key skills:** Demonstrate scoped reconnaissance for **Course workflow and report-ready notes**; preserve timestamp, target, command, raw result, interpretation, and next observed service. Distinguish `Confirmed`, `Tried / no result`, `Untested`, and `Blocked`.
- **Command drill:** Record a timestamp before lab activity; this makes later evidence easier to order.

  ```bash
  date -Is
  ```

- **IppSec:** [Bank — scoped recon and Nmap](https://youtu.be/JRPWFSzFaG0?t=39). Attempt the course exercise first; this retired HTB segment is an optional reasoning example, not an exam recipe.
- **Quiz:** [Day 01: five-question quiz](05-daily-quiz.md#day-01).
### Day 02

**Scope and information sources**

- [ ] **Day 02 — Scope and information sources** — **3 h**
- **Do:** Complete the assigned course lesson and lab exercise for **Scope and information sources**. Record scope, timestamp, command, relevant output, interpretation, tested leads, and next action in a private host note.
- **Read:** [workflow](lessons/01-workflow.md) and [scope/recon](../playbook/stages/01-scope-and-recon.md).
- **Objective:** Separate supplied scope, observed facts, and hypotheses in a concise target record.
- **Key skills:** Demonstrate scoped reconnaissance for **Scope and information sources**; preserve timestamp, target, command, raw result, interpretation, and next observed service. Distinguish `Confirmed`, `Tried / no result`, `Untested`, and `Blocked`.
- **Command drill:** Resolve only the supplied or observed lab name and record the resolver result.

  ```bash
  getent hosts "$DOMAIN"
  ```

- **IppSec:** [Bank — scoped recon and Nmap](https://youtu.be/JRPWFSzFaG0?t=39). Attempt the course exercise first; this retired HTB segment is an optional reasoning example, not an exam recipe.
- **Quiz:** [Day 02: five-question quiz](05-daily-quiz.md#day-02).
### Day 03

**TCP discovery and scan evidence**

- [ ] **Day 03 — TCP discovery and scan evidence** — **3 h**
- **Do:** Complete the assigned course lesson and lab exercise for **TCP discovery and scan evidence**. Record scope, timestamp, command, relevant output, interpretation, tested leads, and next action in a private host note.
- **Read:** [scanning](lessons/13-scanning.md) and [recon commands](../playbook/stages/01-scope-and-recon.md).
- **Objective:** Produce a bounded TCP scan with raw output and a short interpretation of scan limits.
- **Key skills:** Demonstrate scoped reconnaissance for **TCP discovery and scan evidence**; preserve timestamp, target, command, raw result, interpretation, and next observed service. Distinguish `Confirmed`, `Tried / no result`, `Untested`, and `Blocked`.
- **Command drill:** Run one bounded first pass against the assigned host and retain raw output.

  ```bash
  nmap -Pn -n --top-ports 1000 --reason -oA "$HOSTDIR/01-recon/top1000" "$TARGET"
  ```

- **IppSec:** [Bank — scoped recon and Nmap](https://youtu.be/JRPWFSzFaG0?t=39). Attempt the course exercise first; this retired HTB segment is an optional reasoning example, not an exam recipe.
- **Quiz:** [Day 03: five-question quiz](05-daily-quiz.md#day-03).
### Day 04

**Service detection and rechecking results**

- [ ] **Day 04 — Service detection and rechecking results** — **3 h**
- **Do:** Complete the assigned course lesson and lab exercise for **Service detection and rechecking results**. Record scope, timestamp, command, relevant output, interpretation, tested leads, and next action in a private host note.
- **Read:** [enumeration](lessons/02-enumeration.md) and [service enumeration](../playbook/stages/02-service-enumeration.md).
- **Objective:** Confirm service identity on observed ports and resolve one banner/protocol disagreement.
- **Key skills:** Demonstrate scoped reconnaissance for **Service detection and rechecking results**; preserve timestamp, target, command, raw result, interpretation, and next observed service. Distinguish `Confirmed`, `Tried / no result`, `Untested`, and `Blocked`.
- **Command drill:** Identify services on the assigned host and save output for manual follow-up.

  ```bash
  nmap -Pn -n -sV --version-light --reason -oA "$HOSTDIR/01-recon/services" "$TARGET"
  ```

- **IppSec:** [Bank — DNS enumeration](https://youtu.be/JRPWFSzFaG0?t=75). Attempt the course exercise first; this retired HTB segment is an optional reasoning example, not an exam recipe.
- **Quiz:** [Day 04: five-question quiz](05-daily-quiz.md#day-04).
### Day 05

**DNS, SMTP, and SNMP leads**

- [ ] **Day 05 — DNS, SMTP, and SNMP leads** — **3 h**
- **Do:** Complete the assigned course lesson and lab exercise for **DNS, SMTP, and SNMP leads**. Record scope, timestamp, command, relevant output, interpretation, tested leads, and next action in a private host note.
- **Read:** [enumeration](lessons/02-enumeration.md) and [protocol checks](../playbook/stages/02-service-enumeration.md).
- **Objective:** Record supported DNS/protocol queries and distinguish denied, empty, and successful responses.
- **Key skills:** Demonstrate scoped reconnaissance for **DNS, SMTP, and SNMP leads**; preserve timestamp, target, command, raw result, interpretation, and next observed service. Distinguish `Confirmed`, `Tried / no result`, `Untested`, and `Blocked`.
- **Command drill:** Query one evidence-backed DNS record type and preserve server/name/type/result.

  ```bash
  dig @"$DC" "$DOMAIN" SOA +noall +answer
  ```

- **IppSec:** [Bank — DNS enumeration](https://youtu.be/JRPWFSzFaG0?t=75). Attempt the course exercise first; this retired HTB segment is an optional reasoning example, not an exam recipe.
- **Quiz:** [Day 05: five-question quiz](05-daily-quiz.md#day-05).
### Day 06

**SMB and RPC enumeration**

- [ ] **Day 06 — SMB and RPC enumeration** — **3 h**
- **Do:** Complete the assigned course lesson and lab exercise for **SMB and RPC enumeration**. Record scope, timestamp, command, relevant output, interpretation, tested leads, and next action in a private host note.
- **Read:** [enumeration](lessons/02-enumeration.md) and [SMB/RPC commands](../playbook/stages/02-service-enumeration.md).
- **Objective:** Record one anonymous SMB check and one bounded RPC check without overclaiming access.
- **Key skills:** Demonstrate scoped reconnaissance for **SMB and RPC enumeration**; preserve timestamp, target, command, raw result, interpretation, and next observed service. Distinguish `Confirmed`, `Tried / no result`, `Untested`, and `Blocked`.
- **Command drill:** Check one anonymous share-listing case; denial does not prove no shares exist.

  ```bash
  smbclient -N -L "//$TARGET"
  ```

- **IppSec:** [Active — SMB share enumeration](https://youtu.be/jUc1J31DNdw?t=395). Attempt the course exercise first; this retired HTB segment is an optional reasoning example, not an exam recipe.
- **Quiz:** [Day 06: five-question quiz](05-daily-quiz.md#day-06).
### Day 07

**Review and report the recon phase**

- [ ] **Day 07 — Review and report the recon phase** — **2 h**
- **Do:** Complete the assigned course lesson and lab exercise for **Review and report the recon phase**. Record scope, timestamp, command, relevant output, interpretation, tested leads, and next action in a private host note.
- **Read:** [workflow](lessons/01-workflow.md) and [report checklist](../playbook/03-checklists.md).
- **Objective:** Write a recon summary with evidence links, unresolved leads, and next checks.
- **Key skills:** Demonstrate scoped reconnaissance for **Review and report the recon phase**; preserve timestamp, target, command, raw result, interpretation, and next observed service. Distinguish `Confirmed`, `Tried / no result`, `Untested`, and `Blocked`.
- **Command drill:** List evidence file paths; inspect timestamps without dumping contents.

  ```bash
  find "$HOSTDIR/01-recon" -type f -print
  ```

- **IppSec:** [Bank — scoped recon and Nmap](https://youtu.be/JRPWFSzFaG0?t=39). Attempt the course exercise first; this retired HTB segment is an optional reasoning example, not an exam recipe.
- **Quiz:** [Day 07: five-question quiz](05-daily-quiz.md#day-07).

## Week 2 (Days 8-14): web application attacks

OffSec estimates about **24 hours** this week. Focus: web mapping, request handling, and controlled web validation. These estimates can vary; use the official course plan and current exam guide as authoritative.
### Day 08

**Map the web application**

- [ ] **Day 08 — Map the web application** — **3.5 h**
- **Do:** Complete the assigned web lab for **Map the web application**. Capture the original request/response, change one variable, compare against a baseline, and report only behavior demonstrated by evidence.
- **Read:** [web method](lessons/03-web-method.md), [web attacks](lessons/04-web-attacks.md), and [web stage](../playbook/stages/03-web-enumeration-and-testing.md).
- **Objective:** Create a small web map with routes, parameters, authentication state, and baselines.
- **Key skills:** Demonstrate a controlled web test for **Map the web application**; preserve the baseline and changed request, explain what the response proves, and keep the test in the assigned lab.
- **Command drill:** Capture a baseline HTTP response and headers from the observed web service.

  ```bash
  curl -i "http://$TARGET/"
  ```

- **IppSec:** [Magic — initial web review](https://youtu.be/bLIcew9Iot8?t=50). Attempt the course exercise first; this retired HTB segment is an optional reasoning example, not an exam recipe.
- **Quiz:** [Day 08: five-question quiz](05-daily-quiz.md#day-08).
### Day 09

**Burp proxy, history, and Repeater**

- [ ] **Day 09 — Burp proxy, history, and Repeater** — **3.5 h**
- **Do:** Complete the assigned web lab for **Burp proxy, history, and Repeater**. Capture the original request/response, change one variable, compare against a baseline, and report only behavior demonstrated by evidence.
- **Read:** [web method](lessons/03-web-method.md), [web attacks](lessons/04-web-attacks.md), and [web stage](../playbook/stages/03-web-enumeration-and-testing.md).
- **Objective:** Capture a valid request in Burp, resend it in Repeater, and document one controlled change.
- **Key skills:** Demonstrate a controlled web test for **Burp proxy, history, and Repeater**; preserve the baseline and changed request, explain what the response proves, and keep the test in the assigned lab.
- **Command drill:** Use a captured browser request in Burp Repeater; this command provides an independent response baseline.

  ```bash
  curl -i "http://$TARGET/"
  ```

- **IppSec:** [MakeSense — controlled Burp Repeater request](https://youtu.be/Z5DAv-zgrcI?t=902). Attempt the course exercise first; this retired HTB segment is an optional reasoning example, not an exam recipe.
- **Quiz:** [Day 09: five-question quiz](05-daily-quiz.md#day-09).
### Day 10

**Content discovery and APIs**

- [ ] **Day 10 — Content discovery and APIs** — **3.5 h**
- **Do:** Complete the assigned web lab for **Content discovery and APIs**. Capture the original request/response, change one variable, compare against a baseline, and report only behavior demonstrated by evidence.
- **Read:** [web method](lessons/03-web-method.md), [web attacks](lessons/04-web-attacks.md), and [web stage](../playbook/stages/03-web-enumeration-and-testing.md).
- **Objective:** Verify one discovered path or API response against a missing-path/control baseline.
- **Key skills:** Demonstrate a controlled web test for **Content discovery and APIs**; preserve the baseline and changed request, explain what the response proves, and keep the test in the assigned lab.
- **Command drill:** Use a relevant list at a restrained rate against one observed web host; verify candidates manually.

  ```bash
  ffuf -u "http://$TARGET/FUZZ" -w "$WORDLIST" -rate 10 -of json -o "$HOSTDIR/02-enum/content.json"
  ```

- **IppSec:** [Multimaster — API request investigation](https://youtu.be/iwR746pfTEc?t=270). Attempt the course exercise first; this retired HTB segment is an optional reasoning example, not an exam recipe.
- **Quiz:** [Day 10: five-question quiz](05-daily-quiz.md#day-10).
### Day 11

**Path traversal and encoding**

- [ ] **Day 11 — Path traversal and encoding** — **3.5 h**
- **Do:** Complete the assigned web lab for **Path traversal and encoding**. Capture the original request/response, change one variable, compare against a baseline, and report only behavior demonstrated by evidence.
- **Read:** [web method](lessons/03-web-method.md), [web attacks](lessons/04-web-attacks.md), and [web stage](../playbook/stages/03-web-enumeration-and-testing.md).
- **Objective:** Compare one encoded input against a baseline and state whether outside-path access was proven.
- **Key skills:** Demonstrate a controlled web test for **Path traversal and encoding**; preserve the baseline and changed request, explain what the response proves, and keep the test in the assigned lab.
- **Command drill:** Send one controlled encoded value and compare the response with a baseline.

  ```bash
  curl -i -G --data-urlencode "file=VALUE" "$URL/view"
  ```

- **IppSec:** [Conversor — path traversal analysis](https://youtu.be/nQK-1UqwhMA?t=800). Attempt the course exercise first; this retired HTB segment is an optional reasoning example, not an exam recipe.
- **Quiz:** [Day 11: five-question quiz](05-daily-quiz.md#day-11).
### Day 12

**File inclusion and response interpretation**

- [ ] **Day 12 — File inclusion and response interpretation** — **3.5 h**
- **Do:** Complete the assigned web lab for **File inclusion and response interpretation**. Capture the original request/response, change one variable, compare against a baseline, and report only behavior demonstrated by evidence.
- **Read:** [web method](lessons/03-web-method.md), [web attacks](lessons/04-web-attacks.md), and [web stage](../playbook/stages/03-web-enumeration-and-testing.md).
- **Objective:** Distinguish raw file disclosure from server-side interpretation using a benign lab test.
- **Key skills:** Demonstrate a controlled web test for **File inclusion and response interpretation**; preserve the baseline and changed request, explain what the response proves, and keep the test in the assigned lab.
- **Command drill:** Test one benign known file in the authorized lab and distinguish raw disclosure from interpretation.

  ```bash
  curl -i "$URL/view?page=KNOWN_BENIGN_FILE"
  ```

- **IppSec:** [Resource — LFI lead and response interpretation](https://youtu.be/ZIzxodu8axg?t=415). Attempt the course exercise first; this retired HTB segment is an optional reasoning example, not an exam recipe.
- **Quiz:** [Day 12: five-question quiz](05-daily-quiz.md#day-12).
### Day 13

**File upload controls**

- [ ] **Day 13 — File upload controls** — **3.5 h**
- **Do:** Complete the assigned web lab for **File upload controls**. Capture the original request/response, change one variable, compare against a baseline, and report only behavior demonstrated by evidence.
- **Read:** [web method](lessons/03-web-method.md), [web attacks](lessons/04-web-attacks.md), and [web stage](../playbook/stages/03-web-enumeration-and-testing.md).
- **Objective:** Document upload validation, storage, retrieval, and whether execution was actually demonstrated.
- **Key skills:** Demonstrate a controlled web test for **File upload controls**; preserve the baseline and changed request, explain what the response proves, and keep the test in the assigned lab.
- **Command drill:** Use a harmless baseline file to observe the upload response; storage does not prove execution.

  ```bash
  curl -i -F "file=@$BENIGN_FILE" "$URL/upload"
  ```

- **IppSec:** [Magic — upload control discussion](https://youtu.be/bLIcew9Iot8?t=540). Attempt the course exercise first; this retired HTB segment is an optional reasoning example, not an exam recipe.
- **Quiz:** [Day 13: five-question quiz](05-daily-quiz.md#day-13).
### Day 14

**Command injection and week review**

- [ ] **Day 14 — Command injection and week review** — **3.5 h**
- **Do:** Complete the assigned web lab for **Command injection and week review**. Capture the original request/response, change one variable, compare against a baseline, and report only behavior demonstrated by evidence.
- **Read:** [web method](lessons/03-web-method.md), [web attacks](lessons/04-web-attacks.md), and [web stage](../playbook/stages/03-web-enumeration-and-testing.md).
- **Objective:** Validate a harmless input marker with paired requests and report only proven behavior.
- **Key skills:** Demonstrate a controlled web test for **Command injection and week review**; preserve the baseline and changed request, explain what the response proves, and keep the test in the assigned lab.
- **Command drill:** Send a harmless marker to the lab endpoint and compare with a baseline; do not use destructive inputs.

  ```bash
  curl -i -G --data-urlencode "input=LAB_MARKER" "$URL/diagnostic"
  ```

- **IppSec:** [Imagery — command-injection reasoning](https://youtu.be/4sMXhZiNjDE?t=1700). Attempt the course exercise first; this retired HTB segment is an optional reasoning example, not an exam recipe.
- **Quiz:** [Day 14: five-question quiz](05-daily-quiz.md#day-14).

## Week 3 (Days 15-21): SQL injection and client-side attacks

OffSec estimates about **20 hours** this week. Focus: manual SQL reasoning and client-side evidence. These estimates can vary; use the official course plan and current exam guide as authoritative.
### Day 15

**SQL query behavior and input baselines**

- [ ] **Day 15 — SQL query behavior and input baselines** — **3 h**
- **Do:** Complete the assigned manual SQLi/client-side lab for **SQL query behavior and input baselines**. Use paired controls, preserve session state, explain the limits of each result, and retest without hints.
- **Read:** [web attacks](lessons/04-web-attacks.md), [SQL injection](lessons/05-sqli.md), and [client-side boundaries](lessons/14-client-av.md).
- **Objective:** Capture a valid SQL request baseline and identify the input parameter to test.
- **Key skills:** Demonstrate manual reasoning for **SQL query behavior and input baselines**; make controlled comparisons, explain positive and negative evidence, and avoid treating one error or reflection as proof.
- **Command drill:** Capture a valid baseline request before changing one observed input parameter.

  ```bash
  curl -i "$URL/item?id=1"
  ```

- **IppSec:** [Multimaster — manual SQL injection reasoning](https://youtu.be/iwR746pfTEc?t=1530). Attempt the course exercise first; this retired HTB segment is an optional reasoning example, not an exam recipe.
- **Quiz:** [Day 15: five-question quiz](05-daily-quiz.md#day-15).
### Day 16

**Error-based SQL injection**

- [ ] **Day 16 — Error-based SQL injection** — **3 h**
- **Do:** Complete the assigned manual SQLi/client-side lab for **Error-based SQL injection**. Use paired controls, preserve session state, explain the limits of each result, and retest without hints.
- **Read:** [web attacks](lessons/04-web-attacks.md), [SQL injection](lessons/05-sqli.md), and [client-side boundaries](lessons/14-client-av.md).
- **Objective:** Compare a repeatable database error with a valid baseline and state the uncertainty.
- **Key skills:** Demonstrate manual reasoning for **Error-based SQL injection**; make controlled comparisons, explain positive and negative evidence, and avoid treating one error or reflection as proof.
- **Command drill:** Manual request inspection can reveal a repeatable database error; confirm with a controlled baseline.

  ```bash
  curl -i "$URL/item?id=1%27"
  ```

- **IppSec:** [Multimaster — manual SQL injection reasoning](https://youtu.be/iwR746pfTEc?t=1530). Attempt the course exercise first; this retired HTB segment is an optional reasoning example, not an exam recipe.
- **Quiz:** [Day 16: five-question quiz](05-daily-quiz.md#day-16).
### Day 17

**UNION reasoning**

- [ ] **Day 17 — UNION reasoning** — **3 h**
- **Do:** Complete the assigned manual SQLi/client-side lab for **UNION reasoning**. Use paired controls, preserve session state, explain the limits of each result, and retest without hints.
- **Read:** [web attacks](lessons/04-web-attacks.md), [SQL injection](lessons/05-sqli.md), and [client-side boundaries](lessons/14-client-av.md).
- **Objective:** Determine a UNION column alignment hypothesis using controlled NULL tests and record the limit.
- **Key skills:** Demonstrate manual reasoning for **UNION reasoning**; make controlled comparisons, explain positive and negative evidence, and avoid treating one error or reflection as proof.
- **Command drill:** A minimal column-count probe is a lab exercise; use the application’s observed parameter and compare to baseline.

  ```bash
  curl -i "$URL/item?id=1 UNION SELECT NULL,NULL-- -"
  ```

- **IppSec:** [Multimaster — manual SQL injection reasoning](https://youtu.be/iwR746pfTEc?t=1530). Attempt the course exercise first; this retired HTB segment is an optional reasoning example, not an exam recipe.
- **Quiz:** [Day 17: five-question quiz](05-daily-quiz.md#day-17).
### Day 18

**Blind SQL injection**

- [ ] **Day 18 — Blind SQL injection** — **3 h**
- **Do:** Complete the assigned manual SQLi/client-side lab for **Blind SQL injection**. Use paired controls, preserve session state, explain the limits of each result, and retest without hints.
- **Read:** [web attacks](lessons/04-web-attacks.md), [SQL injection](lessons/05-sqli.md), and [client-side boundaries](lessons/14-client-av.md).
- **Objective:** Use matched true/false controls to test a blind response without relying on one noisy difference.
- **Key skills:** Demonstrate manual reasoning for **Blind SQL injection**; make controlled comparisons, explain positive and negative evidence, and avoid treating one error or reflection as proof.
- **Command drill:** Matched true/false requests let you test blind behavior while holding other request state constant.

  ```bash
  curl -i "$URL/item?id=1 AND 1=1"
  ```

- **IppSec:** [Multimaster — manual SQL injection reasoning](https://youtu.be/iwR746pfTEc?t=1530). Attempt the course exercise first; this retired HTB segment is an optional reasoning example, not an exam recipe.
- **Quiz:** [Day 18: five-question quiz](05-daily-quiz.md#day-18).
### Day 19

**Client-side reconnaissance**

- [ ] **Day 19 — Client-side reconnaissance** — **3 h**
- **Do:** Complete the assigned manual SQLi/client-side lab for **Client-side reconnaissance**. Use paired controls, preserve session state, explain the limits of each result, and retest without hints.
- **Read:** [web attacks](lessons/04-web-attacks.md), [SQL injection](lessons/05-sqli.md), and [client-side boundaries](lessons/14-client-av.md).
- **Objective:** Map client-side assets and identify one trust boundary or browser-side data flow.
- **Key skills:** Demonstrate manual reasoning for **Client-side reconnaissance**; make controlled comparisons, explain positive and negative evidence, and avoid treating one error or reflection as proof.
- **Command drill:** Start with the delivered page and browser-visible assets before forming a client-side hypothesis.

  ```bash
  curl -i "$URL/"
  ```

- **IppSec:** [Eloquia — client-side trust boundary](https://youtu.be/aRSUIJXxbDc?t=359). Attempt the course exercise first; this retired HTB segment is an optional reasoning example, not an exam recipe.
- **Quiz:** [Day 19: five-question quiz](05-daily-quiz.md#day-19).
### Day 20

**XSS evidence and boundaries**

- [ ] **Day 20 — XSS evidence and boundaries** — **3 h**
- **Do:** Complete the assigned manual SQLi/client-side lab for **XSS evidence and boundaries**. Use paired controls, preserve session state, explain the limits of each result, and retest without hints.
- **Read:** [web attacks](lessons/04-web-attacks.md), [SQL injection](lessons/05-sqli.md), and [client-side boundaries](lessons/14-client-av.md).
- **Objective:** Test one harmless marker in its exact rendering context and document the affected scope.
- **Key skills:** Demonstrate manual reasoning for **XSS evidence and boundaries**; make controlled comparisons, explain positive and negative evidence, and avoid treating one error or reflection as proof.
- **Command drill:** Use a harmless marker and inspect the rendered context; reflection alone is not proof of script execution.

  ```bash
  curl -i "$URL/search?q=LAB_MARKER"
  ```

- **IppSec:** [Eloquia — client-side trust boundary](https://youtu.be/aRSUIJXxbDc?t=359). Attempt the course exercise first; this retired HTB segment is an optional reasoning example, not an exam recipe.
- **Quiz:** [Day 20: five-question quiz](05-daily-quiz.md#day-20).
### Day 21

**Review SQLi and client-side findings**

- [ ] **Day 21 — Review SQLi and client-side findings** — **2 h**
- **Do:** Complete the assigned manual SQLi/client-side lab for **Review SQLi and client-side findings**. Use paired controls, preserve session state, explain the limits of each result, and retest without hints.
- **Read:** [web attacks](lessons/04-web-attacks.md), [SQL injection](lessons/05-sqli.md), and [client-side boundaries](lessons/14-client-av.md).
- **Objective:** Retest one SQLi/client-side finding unaided and write a concise evidence-backed conclusion.
- **Key skills:** Demonstrate manual reasoning for **Review SQLi and client-side findings**; make controlled comparisons, explain positive and negative evidence, and avoid treating one error or reflection as proof.
- **Command drill:** Re-run one controlled request and preserve the baseline, result, and report evidence.

  ```bash
  curl -i "$URL/"
  ```

- **IppSec:** [Eloquia — client-side trust boundary](https://youtu.be/aRSUIJXxbDc?t=359). Attempt the course exercise first; this retired HTB segment is an optional reasoning example, not an exam recipe.
- **Quiz:** [Day 21: five-question quiz](05-daily-quiz.md#day-21).

## Week 4 (Days 22-28): exploit research and fixing

OffSec estimates about **20 hours** this week. Focus: product identification, source review, and lab-only validation. These estimates can vary; use the official course plan and current exam guide as authoritative.
### Day 22

**Identify the exact product and version**

- [ ] **Day 22 — Identify the exact product and version** — **3 h**
- **Do:** Complete the assigned exploit research lab for **Identify the exact product and version**. Verify exact product/build and prerequisites, inspect source and side effects, then test only in the authorized course lab.
- **Read:** [exploit triage](lessons/06-exploit-triage.md) and [exploit research](../playbook/attacks/04-exploit-research.md).
- **Objective:** Record the exact product, version/build evidence, and confidence before exploit searching.
- **Key skills:** Demonstrate **Identify the exact product and version** by identifying the product/build, reading the source, checking preconditions, recording any change, and validating only in the assigned lab.
- **Command drill:** Search only after identifying the exact product/build; a matching title is a lead, not validation.

  ```bash
  searchsploit "PRODUCT VERSION"
  ```

- **IppSec:** [Nibbles — exploit precondition checks](https://youtu.be/s_0GcRGv6Ds?t=282). Attempt the course exercise first; this retired HTB segment is an optional reasoning example, not an exam recipe.
- **Quiz:** [Day 22: five-question quiz](05-daily-quiz.md#day-22).
### Day 23

**Search and source provenance**

- [ ] **Day 23 — Search and source provenance** — **3 h**
- **Do:** Complete the assigned exploit research lab for **Search and source provenance**. Verify exact product/build and prerequisites, inspect source and side effects, then test only in the authorized course lab.
- **Read:** [exploit triage](lessons/06-exploit-triage.md) and [exploit research](../playbook/attacks/04-exploit-research.md).
- **Objective:** Compare multiple sources and preserve provenance, date, and applicability caveats.
- **Key skills:** Demonstrate **Search and source provenance** by identifying the product/build, reading the source, checking preconditions, recording any change, and validating only in the assigned lab.
- **Command drill:** Review source history and provenance before relying on a public proof of concept.

  ```bash
  git log --oneline --all
  ```

- **IppSec:** [Nibbles — exploit precondition checks](https://youtu.be/s_0GcRGv6Ds?t=282). Attempt the course exercise first; this retired HTB segment is an optional reasoning example, not an exam recipe.
- **Quiz:** [Day 23: five-question quiz](05-daily-quiz.md#day-23).
### Day 24

**Read a proof of concept before running it**

- [ ] **Day 24 — Read a proof of concept before running it** — **3 h**
- **Do:** Complete the assigned exploit research lab for **Read a proof of concept before running it**. Verify exact product/build and prerequisites, inspect source and side effects, then test only in the authorized course lab.
- **Read:** [exploit triage](lessons/06-exploit-triage.md) and [exploit research](../playbook/attacks/04-exploit-research.md).
- **Objective:** Review a complete lab proof of concept and list prerequisites, side effects, and cleanup.
- **Key skills:** Demonstrate **Read a proof of concept before running it** by identifying the product/build, reading the source, checking preconditions, recording any change, and validating only in the assigned lab.
- **Command drill:** Read the full proof of concept, inputs, side effects, and callbacks before running it in a lab.

  ```bash
  sed -n "1,220p" poc.py
  ```

- **IppSec:** [Nibbles — exploit precondition checks](https://youtu.be/s_0GcRGv6Ds?t=282). Attempt the course exercise first; this retired HTB segment is an optional reasoning example, not an exam recipe.
- **Quiz:** [Day 24: five-question quiz](05-daily-quiz.md#day-24).
### Day 25

**Adapt and validate a lab exploit**

- [ ] **Day 25 — Adapt and validate a lab exploit** — **3 h**
- **Do:** Complete the assigned exploit research lab for **Adapt and validate a lab exploit**. Verify exact product/build and prerequisites, inspect source and side effects, then test only in the authorized course lab.
- **Read:** [exploit triage](lessons/06-exploit-triage.md) and [exploit research](../playbook/attacks/04-exploit-research.md).
- **Objective:** Make the smallest justified lab-only change and preserve a before/after diff.
- **Key skills:** Demonstrate **Adapt and validate a lab exploit** by identifying the product/build, reading the source, checking preconditions, recording any change, and validating only in the assigned lab.
- **Command drill:** A focused diff records exactly what you changed in a course-lab proof of concept.

  ```bash
  git diff -- poc.py
  ```

- **IppSec:** [Nibbles — exploit precondition checks](https://youtu.be/s_0GcRGv6Ds?t=282). Attempt the course exercise first; this retired HTB segment is an optional reasoning example, not an exam recipe.
- **Quiz:** [Day 25: five-question quiz](05-daily-quiz.md#day-25).
### Day 26

**Compile and troubleshoot assigned exploit code**

- [ ] **Day 26 — Compile and troubleshoot assigned exploit code** — **3 h**
- **Do:** Complete the assigned exploit research lab for **Compile and troubleshoot assigned exploit code**. Verify exact product/build and prerequisites, inspect source and side effects, then test only in the authorized course lab.
- **Read:** [exploit triage](lessons/06-exploit-triage.md) and [exploit research](../playbook/attacks/04-exploit-research.md).
- **Objective:** Compile the assigned lab source and record compiler output, architecture, and artifact hash.
- **Key skills:** Demonstrate **Compile and troubleshoot assigned exploit code** by identifying the product/build, reading the source, checking preconditions, recording any change, and validating only in the assigned lab.
- **Command drill:** Check the source and compile diagnostics before executing a lab program.

  ```bash
  file exploit.c && gcc -Wall -Wextra -o exploit exploit.c
  ```

- **IppSec:** [Nibbles — exploit precondition checks](https://youtu.be/s_0GcRGv6Ds?t=282). Attempt the course exercise first; this retired HTB segment is an optional reasoning example, not an exam recipe.
- **Quiz:** [Day 26: five-question quiz](05-daily-quiz.md#day-26).
### Day 27

**Exploit validation and reporting**

- [ ] **Day 27 — Exploit validation and reporting** — **3 h**
- **Do:** Complete the assigned exploit research lab for **Exploit validation and reporting**. Verify exact product/build and prerequisites, inspect source and side effects, then test only in the authorized course lab.
- **Read:** [exploit triage](lessons/06-exploit-triage.md) and [exploit research](../playbook/attacks/04-exploit-research.md).
- **Objective:** Reproduce one lab result and capture the source, invocation, output, and limitations.
- **Key skills:** Demonstrate **Exploit validation and reporting** by identifying the product/build, reading the source, checking preconditions, recording any change, and validating only in the assigned lab.
- **Command drill:** Preserve source identity and timestamp so the tested artifact can be reported accurately.

  ```bash
  sha256sum exploit.c; date -Is
  ```

- **IppSec:** [Nibbles — exploit precondition checks](https://youtu.be/s_0GcRGv6Ds?t=282). Attempt the course exercise first; this retired HTB segment is an optional reasoning example, not an exam recipe.
- **Quiz:** [Day 27: five-question quiz](05-daily-quiz.md#day-27).
### Day 28

**Weekly review and no-hint retest**

- [ ] **Day 28 — Weekly review and no-hint retest** — **2 h**
- **Do:** Complete the assigned exploit research lab for **Weekly review and no-hint retest**. Verify exact product/build and prerequisites, inspect source and side effects, then test only in the authorized course lab.
- **Read:** [exploit triage](lessons/06-exploit-triage.md) and [exploit research](../playbook/attacks/04-exploit-research.md).
- **Objective:** Retest without hints; list unresolved prerequisites and park stale leads.
- **Key skills:** Demonstrate **Weekly review and no-hint retest** by identifying the product/build, reading the source, checking preconditions, recording any change, and validating only in the assigned lab.
- **Command drill:** Review unfinished changes and record the next evidence-backed retest before ending the session.

  ```bash
  git status --short
  ```

- **IppSec:** [Nibbles — exploit precondition checks](https://youtu.be/s_0GcRGv6Ds?t=282). Attempt the course exercise first; this retired HTB segment is an optional reasoning example, not an exam recipe.
- **Quiz:** [Day 28: five-question quiz](05-daily-quiz.md#day-28).

## Week 5 (Days 29-35): password attacks and AV concepts

OffSec estimates about **20 hours** this week. Focus: password/hash reasoning and exam-boundary review. These estimates can vary; use the official course plan and current exam guide as authoritative.
### Day 29

**Password-attack decision making**

- [ ] **Day 29 — Password-attack decision making** — **3 h**
- **Do:** Complete the relevant password/authentication exercise for **Password-attack decision making**. Identify the artifact and context first; keep secrets and any recovered values in the private lab workspace.
- **Read:** [password attacks](lessons/07-passwords.md) and [client/AV boundaries](lessons/14-client-av.md).
- **Objective:** Choose an offline or online credential test from the evidence and define the allowed boundary.
- **Key skills:** Demonstrate **Password-attack decision making** by distinguishing offline analysis from online authentication, validating format and context, protecting secrets, and defining a stop condition.
- **Command drill:** First decide whether evidence supports offline hash analysis or an explicitly authorized online authentication test.

  ```bash
  printf "Offline analysis only: %s\n" "$HASHFILE"
  ```

- **IppSec:** [Forest — Kerberos ticket and credential context](https://youtu.be/H9FcE_FMZio?t=1770). Attempt the course exercise first; this retired HTB segment is an optional reasoning example, not an exam recipe.
- **Quiz:** [Day 29: five-question quiz](05-daily-quiz.md#day-29).
### Day 30

**Identify and preserve hash formats**

- [ ] **Day 30 — Identify and preserve hash formats** — **3 h**
- **Do:** Complete the relevant password/authentication exercise for **Identify and preserve hash formats**. Identify the artifact and context first; keep secrets and any recovered values in the private lab workspace.
- **Read:** [password attacks](lessons/07-passwords.md) and [client/AV boundaries](lessons/14-client-av.md).
- **Objective:** Identify a candidate hash format from structure and source, preserving the original sample privately.
- **Key skills:** Demonstrate **Identify and preserve hash formats** by distinguishing offline analysis from online authentication, validating format and context, protecting secrets, and defining a stop condition.
- **Command drill:** Identify candidate formats, then validate against source/context before selecting a local cracking mode.

  ```bash
  hashid -m "$HASH"
  ```

- **IppSec:** [Forest — Kerberos ticket and credential context](https://youtu.be/H9FcE_FMZio?t=1770). Attempt the course exercise first; this retired HTB segment is an optional reasoning example, not an exam recipe.
- **Quiz:** [Day 30: five-question quiz](05-daily-quiz.md#day-30).
### Day 31

**Wordlist selection and mutation**

- [ ] **Day 31 — Wordlist selection and mutation** — **3 h**
- **Do:** Complete the relevant password/authentication exercise for **Wordlist selection and mutation**. Identify the artifact and context first; keep secrets and any recovered values in the private lab workspace.
- **Read:** [password attacks](lessons/07-passwords.md) and [client/AV boundaries](lessons/14-client-av.md).
- **Objective:** Select a relevant wordlist or mutation and explain why it fits the lab evidence.
- **Key skills:** Demonstrate **Wordlist selection and mutation** by distinguishing offline analysis from online authentication, validating format and context, protecting secrets, and defining a stop condition.
- **Command drill:** Check that a relevant supplied wordlist exists and is readable before using it in an authorized lab.

  ```bash
  wc -l "$WORDLIST"; head -n 5 "$WORDLIST"
  ```

- **IppSec:** [Forest — Kerberos ticket and credential context](https://youtu.be/H9FcE_FMZio?t=1770). Attempt the course exercise first; this retired HTB segment is an optional reasoning example, not an exam recipe.
- **Quiz:** [Day 31: five-question quiz](05-daily-quiz.md#day-31).
### Day 32

**Offline hash cracking**

- [ ] **Day 32 — Offline hash cracking** — **3 h**
- **Do:** Complete the relevant password/authentication exercise for **Offline hash cracking**. Identify the artifact and context first; keep secrets and any recovered values in the private lab workspace.
- **Read:** [password attacks](lessons/07-passwords.md) and [client/AV boundaries](lessons/14-client-av.md).
- **Objective:** Run one local hash test with a validated format and record method and result without exposing secrets.
- **Key skills:** Demonstrate **Offline hash cracking** by distinguishing offline analysis from online authentication, validating format and context, protecting secrets, and defining a stop condition.
- **Command drill:** Check local cracking results using the validated format; keep secrets out of public notes.

  ```bash
  john --show --format="$FORMAT" "$HASHFILE"
  ```

- **IppSec:** [Forest — Kerberos ticket and credential context](https://youtu.be/H9FcE_FMZio?t=1770). Attempt the course exercise first; this retired HTB segment is an optional reasoning example, not an exam recipe.
- **Quiz:** [Day 32: five-question quiz](05-daily-quiz.md#day-32).
### Day 33

**SSH key and password-manager formats**

- [ ] **Day 33 — SSH key and password-manager formats** — **3 h**
- **Do:** Complete the relevant password/authentication exercise for **SSH key and password-manager formats**. Identify the artifact and context first; keep secrets and any recovered values in the private lab workspace.
- **Read:** [password attacks](lessons/07-passwords.md) and [client/AV boundaries](lessons/14-client-av.md).
- **Objective:** Identify key or vault artifact type and preserve private material with restrictive permissions.
- **Key skills:** Demonstrate **SSH key and password-manager formats** by distinguishing offline analysis from online authentication, validating format and context, protecting secrets, and defining a stop condition.
- **Command drill:** Identify a key safely and preserve permissions; do not expose private key contents.

  ```bash
  file "$KEYFILE"; ssh-keygen -lf "$KEYFILE"
  ```

- **IppSec:** [Forest — Kerberos ticket and credential context](https://youtu.be/H9FcE_FMZio?t=1770). Attempt the course exercise first; this retired HTB segment is an optional reasoning example, not an exam recipe.
- **Quiz:** [Day 33: five-question quiz](05-daily-quiz.md#day-33).
### Day 34

**Windows authentication and Kerberos hash concepts**

- [ ] **Day 34 — Windows authentication and Kerberos hash concepts** — **3 h**
- **Do:** Complete the relevant password/authentication exercise for **Windows authentication and Kerberos hash concepts**. Identify the artifact and context first; keep secrets and any recovered values in the private lab workspace.
- **Read:** [password attacks](lessons/07-passwords.md) and [client/AV boundaries](lessons/14-client-av.md).
- **Objective:** Classify one Windows authentication artifact and explain what a recovered ticket/hash does not prove.
- **Key skills:** Demonstrate **Windows authentication and Kerberos hash concepts** by distinguishing offline analysis from online authentication, validating format and context, protecting secrets, and defining a stop condition.
- **Command drill:** Read the installed helper syntax first; use only the specific authorized lab domain and validated identity list.

  ```bash
  impacket-GetNPUsers -h
  ```

- **IppSec:** [Forest — Kerberos ticket and credential context](https://youtu.be/H9FcE_FMZio?t=1770). Attempt the course exercise first; this retired HTB segment is an optional reasoning example, not an exam recipe.
- **Quiz:** [Day 34: five-question quiz](05-daily-quiz.md#day-34).
### Day 35

**AV learning boundaries and weekly review**

- [ ] **Day 35 — AV learning boundaries and weekly review** — **2 h**
- **Do:** Complete the relevant password/authentication exercise for **AV learning boundaries and weekly review**. Identify the artifact and context first; keep secrets and any recovered values in the private lab workspace.
- **Read:** [password attacks](lessons/07-passwords.md) and [client/AV boundaries](lessons/14-client-av.md).
- **Objective:** State which AV topic is course-lab-only and verify the current exam policy boundary.
- **Key skills:** Demonstrate **AV learning boundaries and weekly review** by distinguishing offline analysis from online authentication, validating format and context, protecting secrets, and defining a stop condition.
- **Command drill:** Study host/platform context in the assigned lab; do not apply AV-evasion techniques in an exam.

  ```powershell
  Get-ComputerInfo | Select-Object WindowsProductName,OsVersion
  ```

- **IppSec:** [Scrambled — Windows privilege context](https://www.youtube.com/watch?v=_8FE3JZIPfo&t=1800s). Attempt the course exercise first; this retired HTB segment is an optional reasoning example, not an exam recipe.
- **Quiz:** [Day 35: five-question quiz](05-daily-quiz.md#day-35).

## Week 6 (Days 36-42): Linux and Windows privilege escalation

OffSec estimates about **24 hours** this week. Focus: manual host enumeration and evidence-led escalation. These estimates can vary; use the official course plan and current exam guide as authoritative.
### Day 36

**Linux identity and host context**

- [ ] **Day 36 — Linux identity and host context** — **3.5 h**
- **Do:** Complete the assigned host lab for **Linux identity and host context**. Start with identity and system context, enumerate manually, validate one evidence-backed lead, then repeat relevant checks after a privilege change.
- **Read:** [Linux privilege escalation](lessons/08-linux-privesc.md) and [Linux stage](../playbook/stages/04-linux-enumeration-and-escalation.md).
- **Objective:** Record Linux user, groups, OS, kernel, network context, and time before escalation checks.
- **Key skills:** Demonstrate **Linux identity and host context** by establishing effective identity and host context, checking relevant configuration/permissions, validating one hypothesis, and re-enumerating after access changes.
- **Command drill:** Record current Linux user, host, and time before interpreting local enumeration.

  ```bash
  id; hostname; date -Is
  ```

- **IppSec:** [Nibbles — Linux shell and local context](https://youtu.be/s_0GcRGv6Ds?t=1493). Attempt the course exercise first; this retired HTB segment is an optional reasoning example, not an exam recipe.
- **Quiz:** [Day 36: five-question quiz](05-daily-quiz.md#day-36).
### Day 37

**Linux processes, network, and services**

- [ ] **Day 37 — Linux processes, network, and services** — **3.5 h**
- **Do:** Complete the assigned host lab for **Linux processes, network, and services**. Start with identity and system context, enumerate manually, validate one evidence-backed lead, then repeat relevant checks after a privilege change.
- **Read:** [Linux privilege escalation](lessons/08-linux-privesc.md) and [Linux stage](../playbook/stages/04-linux-enumeration-and-escalation.md).
- **Objective:** Map relevant processes, sockets, and services to a testable lead with ownership/context.
- **Key skills:** Demonstrate **Linux processes, network, and services** by establishing effective identity and host context, checking relevant configuration/permissions, validating one hypothesis, and re-enumerating after access changes.
- **Command drill:** Review processes and listening sockets as leads; validate ownership, reachability, and context.

  ```bash
  ps auxww; ss -lntup
  ```

- **IppSec:** [Nibbles — Linux shell and local context](https://youtu.be/s_0GcRGv6Ds?t=1493). Attempt the course exercise first; this retired HTB segment is an optional reasoning example, not an exam recipe.
- **Quiz:** [Day 37: five-question quiz](05-daily-quiz.md#day-37).
### Day 38

**Linux sudo, SUID, and capabilities**

- [ ] **Day 38 — Linux sudo, SUID, and capabilities** — **3.5 h**
- **Do:** Complete the assigned host lab for **Linux sudo, SUID, and capabilities**. Start with identity and system context, enumerate manually, validate one evidence-backed lead, then repeat relevant checks after a privilege change.
- **Read:** [Linux privilege escalation](lessons/08-linux-privesc.md) and [Linux stage](../playbook/stages/04-linux-enumeration-and-escalation.md).
- **Objective:** Check sudo, SUID, and capabilities; validate one candidate’s invocation and effective identity.
- **Key skills:** Demonstrate **Linux sudo, SUID, and capabilities** by establishing effective identity and host context, checking relevant configuration/permissions, validating one hypothesis, and re-enumerating after access changes.
- **Command drill:** Enumerate sudo/SUID candidates, then verify effective permissions and invocation conditions.

  ```bash
  sudo -l; find / -perm -4000 -type f 2>/dev/null
  ```

- **IppSec:** [Nibbles — Linux shell and local context](https://youtu.be/s_0GcRGv6Ds?t=1493). Attempt the course exercise first; this retired HTB segment is an optional reasoning example, not an exam recipe.
- **Quiz:** [Day 38: five-question quiz](05-daily-quiz.md#day-38).
### Day 39

**Linux scheduled tasks and writable paths**

- [ ] **Day 39 — Linux scheduled tasks and writable paths** — **3.5 h**
- **Do:** Complete the assigned host lab for **Linux scheduled tasks and writable paths**. Start with identity and system context, enumerate manually, validate one evidence-backed lead, then repeat relevant checks after a privilege change.
- **Read:** [Linux privilege escalation](lessons/08-linux-privesc.md) and [Linux stage](../playbook/stages/04-linux-enumeration-and-escalation.md).
- **Objective:** Trace one scheduled task or writable path to its owner, trigger, and data/control flow.
- **Key skills:** Demonstrate **Linux scheduled tasks and writable paths** by establishing effective identity and host context, checking relevant configuration/permissions, validating one hypothesis, and re-enumerating after access changes.
- **Command drill:** Inspect scheduled-task definitions and trace whether a relevant path is writable and executed.

  ```bash
  find /etc/cron* -maxdepth 2 -type f -ls 2>/dev/null
  ```

- **IppSec:** [Nibbles — Linux shell and local context](https://youtu.be/s_0GcRGv6Ds?t=1493). Attempt the course exercise first; this retired HTB segment is an optional reasoning example, not an exam recipe.
- **Quiz:** [Day 39: five-question quiz](05-daily-quiz.md#day-39).
### Day 40

**Linux evidence, validation, and re-enumeration**

- [ ] **Day 40 — Linux evidence, validation, and re-enumeration** — **3.5 h**
- **Do:** Complete the assigned host lab for **Linux evidence, validation, and re-enumeration**. Start with identity and system context, enumerate manually, validate one evidence-backed lead, then repeat relevant checks after a privilege change.
- **Read:** [Linux privilege escalation](lessons/08-linux-privesc.md) and [Linux stage](../playbook/stages/04-linux-enumeration-and-escalation.md).
- **Objective:** Validate one privilege hypothesis, retest identity, and record what changed after access.
- **Key skills:** Demonstrate **Linux evidence, validation, and re-enumeration** by establishing effective identity and host context, checking relevant configuration/permissions, validating one hypothesis, and re-enumerating after access changes.
- **Command drill:** Recheck identity and privilege evidence after a change; an earlier result may no longer describe context.

  ```bash
  id; sudo -n -l 2>&1; date -Is
  ```

- **IppSec:** [Nibbles — Linux shell and local context](https://youtu.be/s_0GcRGv6Ds?t=1493). Attempt the course exercise first; this retired HTB segment is an optional reasoning example, not an exam recipe.
- **Quiz:** [Day 40: five-question quiz](05-daily-quiz.md#day-40).
### Day 41

**Windows identity and host context**

- [ ] **Day 41 — Windows identity and host context** — **3.5 h**
- **Do:** Complete the assigned host lab for **Windows identity and host context**. Start with identity and system context, enumerate manually, validate one evidence-backed lead, then repeat relevant checks after a privilege change.
- **Read:** [Windows privilege escalation](lessons/09-windows-privesc.md) and [Windows stage](../playbook/stages/05-windows-enumeration-and-escalation.md).
- **Objective:** Record Windows user, groups, integrity/token privileges, host, OS, and time.
- **Key skills:** Demonstrate **Windows identity and host context** by establishing effective identity and host context, checking relevant configuration/permissions, validating one hypothesis, and re-enumerating after access changes.
- **Command drill:** Record Windows account, groups, and token privileges before selecting local checks.

  ```cmd
  whoami /all
  ```

- **IppSec:** [Scrambled — Windows privilege context](https://www.youtube.com/watch?v=_8FE3JZIPfo&t=1800s). Attempt the course exercise first; this retired HTB segment is an optional reasoning example, not an exam recipe.
- **Quiz:** [Day 41: five-question quiz](05-daily-quiz.md#day-41).
### Day 42

**Windows services and scheduled tasks**

- [ ] **Day 42 — Windows services and scheduled tasks** — **3.5 h**
- **Do:** Complete the assigned host lab for **Windows services and scheduled tasks**. Start with identity and system context, enumerate manually, validate one evidence-backed lead, then repeat relevant checks after a privilege change.
- **Read:** [Windows privilege escalation](lessons/09-windows-privesc.md) and [Windows stage](../playbook/stages/05-windows-enumeration-and-escalation.md).
- **Objective:** Map a service/task configuration to its run-as identity, path permissions, and trigger.
- **Key skills:** Demonstrate **Windows services and scheduled tasks** by establishing effective identity and host context, checking relevant configuration/permissions, validating one hypothesis, and re-enumerating after access changes.
- **Command drill:** Inspect service configuration and account context; validate any writable path and trigger safely in a lab.

  ```powershell
  Get-CimInstance Win32_Service | Select Name,StartName,State,PathName
  ```

- **IppSec:** [Scrambled — Windows privilege context](https://www.youtube.com/watch?v=_8FE3JZIPfo&t=1800s). Attempt the course exercise first; this retired HTB segment is an optional reasoning example, not an exam recipe.
- **Quiz:** [Day 42: five-question quiz](05-daily-quiz.md#day-42).

## Week 7 (Days 43-49): port forwarding and tunneling

OffSec estimates about **20 hours** this week. Focus: single-route forwarding, validation, and teardown. These estimates can vary; use the official course plan and current exam guide as authoritative.
### Day 43

**Local port forwarding**

- [ ] **Day 43 — Local port forwarding** — **3 h**
- **Do:** Complete the assigned isolated-lab exercise for **Local port forwarding**. Draw source, jump host, listener, and destination before configuring one route; verify reachability and teardown.
- **Read:** [tunneling](lessons/11-pivoting.md) and [tunnel lab notes](../playbook/attacks/07-advanced-tunneling-labs.md).
- **Objective:** Create one loopback-bound SSH local forward and prove the intended lab service is reachable.
- **Key skills:** Demonstrate **Local port forwarding** by drawing the route, identifying endpoints and listener, validating one authorized service path, then verifying teardown.
- **Command drill:** A local forward maps one local port to one justified lab destination; bind to loopback.

  ```bash
  ssh -N -L 127.0.0.1:LOCAL_PORT:DEST:DEST_PORT USER@JUMP
  ```

- **IppSec:** [Drive — forward and service check](https://youtu.be/HM8_Pf8zxko?t=1380). Attempt the course exercise first; this retired HTB segment is an optional reasoning example, not an exam recipe.
- **Quiz:** [Day 43: five-question quiz](05-daily-quiz.md#day-43).
### Day 44

**Dynamic forwarding and proxy behavior**

- [ ] **Day 44 — Dynamic forwarding and proxy behavior** — **3 h**
- **Do:** Complete the assigned isolated-lab exercise for **Dynamic forwarding and proxy behavior**. Draw source, jump host, listener, and destination before configuring one route; verify reachability and teardown.
- **Read:** [tunneling](lessons/11-pivoting.md) and [tunnel lab notes](../playbook/attacks/07-advanced-tunneling-labs.md).
- **Objective:** Create a SOCKS route, identify where name resolution occurs, and test one authorized destination.
- **Key skills:** Demonstrate **Dynamic forwarding and proxy behavior** by drawing the route, identifying endpoints and listener, validating one authorized service path, then verifying teardown.
- **Command drill:** A dynamic forward creates a local SOCKS listener; it does not itself authorize or prove access to a destination.

  ```bash
  ssh -N -D 127.0.0.1:1080 USER@JUMP
  ```

- **IppSec:** [Anubis — proxy path check](https://youtu.be/tEwH1FeH1mw?t=1914). Attempt the course exercise first; this retired HTB segment is an optional reasoning example, not an exam recipe.
- **Quiz:** [Day 44: five-question quiz](05-daily-quiz.md#day-44).
### Day 45

**Windows-native forwarding concepts**

- [ ] **Day 45 — Windows-native forwarding concepts** — **3 h**
- **Do:** Complete the assigned isolated-lab exercise for **Windows-native forwarding concepts**. Draw source, jump host, listener, and destination before configuring one route; verify reachability and teardown.
- **Read:** [tunneling](lessons/11-pivoting.md) and [tunnel lab notes](../playbook/attacks/07-advanced-tunneling-labs.md).
- **Objective:** Inspect one Windows port-proxy path and document listener, destination, and teardown.
- **Key skills:** Demonstrate **Windows-native forwarding concepts** by drawing the route, identifying endpoints and listener, validating one authorized service path, then verifying teardown.
- **Command drill:** Inspect configured Windows port-proxy entries before changing or relying on a route.

  ```cmd
  netsh interface portproxy show all
  ```

- **IppSec:** [Granny/Grandpa — Plink tunneling discussion](https://youtu.be/HQkDL-xh7es). Attempt the course exercise first; this retired HTB segment is an optional reasoning example, not an exam recipe.
- **Quiz:** [Day 45: five-question quiz](05-daily-quiz.md#day-45).
### Day 46

**Socat and one-port relay**

- [ ] **Day 46 — Socat and one-port relay** — **3 h**
- **Do:** Complete the assigned isolated-lab exercise for **Socat and one-port relay**. Draw source, jump host, listener, and destination before configuring one route; verify reachability and teardown.
- **Read:** [tunneling](lessons/11-pivoting.md) and [tunnel lab notes](../playbook/attacks/07-advanced-tunneling-labs.md).
- **Objective:** Configure one authorized relay in the isolated lab and verify the bound interface and destination.
- **Key skills:** Demonstrate **Socat and one-port relay** by drawing the route, identifying endpoints and listener, validating one authorized service path, then verifying teardown.
- **Command drill:** Confirm the local relay tool and version before following the assigned lab’s one-port relay exercise.

  ```bash
  socat -V
  ```

- **IppSec:** [Drive — forward and service check](https://youtu.be/HM8_Pf8zxko?t=1380). Attempt the course exercise first; this retired HTB segment is an optional reasoning example, not an exam recipe.
- **Quiz:** [Day 46: five-question quiz](05-daily-quiz.md#day-46).
### Day 47

**Validate names, routes, and service reachability**

- [ ] **Day 47 — Validate names, routes, and service reachability** — **3 h**
- **Do:** Complete the assigned isolated-lab exercise for **Validate names, routes, and service reachability**. Draw source, jump host, listener, and destination before configuring one route; verify reachability and teardown.
- **Read:** [tunneling](lessons/11-pivoting.md) and [tunnel lab notes](../playbook/attacks/07-advanced-tunneling-labs.md).
- **Objective:** Resolve one service name and route from the correct network context before connecting.
- **Key skills:** Demonstrate **Validate names, routes, and service reachability** by drawing the route, identifying endpoints and listener, validating one authorized service path, then verifying teardown.
- **Command drill:** Check local routing and name resolution separately before testing the one observed service.

  ```bash
  ip route; getent hosts "$NAME"
  ```

- **IppSec:** [Drive — forward and service check](https://youtu.be/HM8_Pf8zxko?t=1380). Attempt the course exercise first; this retired HTB segment is an optional reasoning example, not an exam recipe.
- **Quiz:** [Day 47: five-question quiz](05-daily-quiz.md#day-47).
### Day 48

**Tunneling failure triage**

- [ ] **Day 48 — Tunneling failure triage** — **3 h**
- **Do:** Complete the assigned isolated-lab exercise for **Tunneling failure triage**. Draw source, jump host, listener, and destination before configuring one route; verify reachability and teardown.
- **Read:** [tunneling](lessons/11-pivoting.md) and [tunnel lab notes](../playbook/attacks/07-advanced-tunneling-labs.md).
- **Objective:** Diagnose a failed tunnel one layer at a time and identify the failing endpoint or route.
- **Key skills:** Demonstrate **Tunneling failure triage** by drawing the route, identifying endpoints and listener, validating one authorized service path, then verifying teardown.
- **Command drill:** Check listener and route layers independently to locate a forwarding failure.

  ```bash
  ss -lntp; ip route get "$DEST_IP"
  ```

- **IppSec:** [Anubis — proxy path check](https://youtu.be/tEwH1FeH1mw?t=1914). Attempt the course exercise first; this retired HTB segment is an optional reasoning example, not an exam recipe.
- **Quiz:** [Day 48: five-question quiz](05-daily-quiz.md#day-48).
### Day 49

**Teardown, route diagram, and weekly review**

- [ ] **Day 49 — Teardown, route diagram, and weekly review** — **2 h**
- **Do:** Complete the assigned isolated-lab exercise for **Teardown, route diagram, and weekly review**. Draw source, jump host, listener, and destination before configuring one route; verify reachability and teardown.
- **Read:** [tunneling](lessons/11-pivoting.md) and [tunnel lab notes](../playbook/attacks/07-advanced-tunneling-labs.md).
- **Objective:** Remove the lab forward/relay and verify listeners and routes are back to baseline.
- **Key skills:** Demonstrate **Teardown, route diagram, and weekly review** by drawing the route, identifying endpoints and listener, validating one authorized service path, then verifying teardown.
- **Command drill:** Capture current listeners and routes before teardown, then verify they are gone.

  ```bash
  ss -lntp; ip route
  ```

- **IppSec:** [Drive — forward and service check](https://youtu.be/HM8_Pf8zxko?t=1380). Attempt the course exercise first; this retired HTB segment is an optional reasoning example, not an exam recipe.
- **Quiz:** [Day 49: five-question quiz](05-daily-quiz.md#day-49).

## Week 8 (Days 50-56): advanced tunneling and Metasploit

OffSec estimates about **20 hours** this week. Focus: course-lab tunnel concepts and framework restrictions. These estimates can vary; use the official course plan and current exam guide as authoritative.
### Day 50

**Chisel route concepts**

- [ ] **Day 50 — Chisel route concepts** — **3 h**
- **Do:** Complete the assigned isolated-lab exercise for **Chisel route concepts**. Draw source, jump host, listener, and destination before configuring one route; verify reachability and teardown.
- **Read:** [tunneling](lessons/11-pivoting.md) and [tunnel lab notes](../playbook/attacks/07-advanced-tunneling-labs.md).
- **Objective:** Explain Chisel client/server roles, route endpoints, and one tested authorized forward.
- **Key skills:** Demonstrate **Chisel route concepts** by drawing the route, identifying endpoints and listener, validating one authorized service path, then verifying teardown.
- **Command drill:** Review the installed client/server syntax and map each endpoint before creating a lab route.

  ```bash
  chisel --help
  ```

- **IppSec:** [Buff — Chisel forward to a backend service](https://youtu.be/-KBm3tBNK74?t=1647). Attempt the course exercise first; this retired HTB segment is an optional reasoning example, not an exam recipe.
- **Quiz:** [Day 50: five-question quiz](05-daily-quiz.md#day-50).
### Day 51

**DNS tunneling concepts**

- [ ] **Day 51 — DNS tunneling concepts** — **3 h**
- **Do:** Complete the assigned isolated-lab exercise for **DNS tunneling concepts**. Draw source, jump host, listener, and destination before configuring one route; verify reachability and teardown.
- **Read:** [tunneling](lessons/11-pivoting.md) and [tunnel lab notes](../playbook/attacks/07-advanced-tunneling-labs.md).
- **Objective:** Explain DNS-tunnel topology and prerequisites in an isolated lab without contacting public infrastructure.
- **Key skills:** Demonstrate **DNS tunneling concepts** by drawing the route, identifying endpoints and listener, validating one authorized service path, then verifying teardown.
- **Command drill:** Review lab-only DNS-tunnel roles and prerequisites; do not point tunnel clients at public infrastructure.

  ```bash
  dnscat2 --help
  ```

- **IppSec:** [Buff — Chisel forward to a backend service](https://youtu.be/-KBm3tBNK74?t=1647). Attempt the course exercise first; this retired HTB segment is an optional reasoning example, not an exam recipe.
- **Quiz:** [Day 51: five-question quiz](05-daily-quiz.md#day-51).
### Day 52

**Metasploit console and auxiliary modules**

- [ ] **Day 52 — Metasploit console and auxiliary modules** — **3 h**
- **Do:** Complete the relevant course-framework exercise for **Metasploit console and auxiliary modules**. Review the module type and action, identify the single assigned lab target, compare with manual evidence, and follow current exam restrictions.
- **Read:** [Metasploit boundaries](lessons/15-metasploit.md) and [tool policy](../playbook/05-tool-index.md).
- **Objective:** Identify an auxiliary module’s action, target, and output; compare it with a manual check.
- **Key skills:** Demonstrate **Metasploit console and auxiliary modules** by identifying the module/action and target, checking current restrictions, retaining a manual baseline, and preserving session evidence.
- **Command drill:** Use the framework help to understand module categories; auxiliary checks still need scope review.

  ```bash
  msfconsole -q -x "help; exit"
  ```

- **IppSec:** [Blue — module context and framework boundaries](https://youtu.be/YRsfX6DW10E?t=390). Attempt the course exercise first; this retired HTB segment is an optional reasoning example, not an exam recipe.
- **Quiz:** [Day 52: five-question quiz](05-daily-quiz.md#day-52).
### Day 53

**Exploit modules and one-target restriction**

- [ ] **Day 53 — Exploit modules and one-target restriction** — **3 h**
- **Do:** Complete the relevant course-framework exercise for **Exploit modules and one-target restriction**. Review the module type and action, identify the single assigned lab target, compare with manual evidence, and follow current exam restrictions.
- **Read:** [Metasploit boundaries](lessons/15-metasploit.md) and [tool policy](../playbook/05-tool-index.md).
- **Objective:** Review the selected exploit module’s target and restrictions before a single authorized lab use.
- **Key skills:** Demonstrate **Exploit modules and one-target restriction** by identifying the module/action and target, checking current restrictions, retaining a manual baseline, and preserving session evidence.
- **Command drill:** Search metadata for one confirmed product and validate restrictions before any module check or run.

  ```bash
  msfconsole -q -x "search type:exploit name:PRODUCT; exit"
  ```

- **IppSec:** [Blue — module context and framework boundaries](https://youtu.be/YRsfX6DW10E?t=390). Attempt the course exercise first; this retired HTB segment is an optional reasoning example, not an exam recipe.
- **Quiz:** [Day 53: five-question quiz](05-daily-quiz.md#day-53).
### Day 54

**Payload stages and session evidence**

- [ ] **Day 54 — Payload stages and session evidence** — **3 h**
- **Do:** Complete the relevant course-framework exercise for **Payload stages and session evidence**. Review the module type and action, identify the single assigned lab target, compare with manual evidence, and follow current exam restrictions.
- **Read:** [Metasploit boundaries](lessons/15-metasploit.md) and [tool policy](../playbook/05-tool-index.md).
- **Objective:** Explain payload/session compatibility and capture session identity and host context.
- **Key skills:** Demonstrate **Payload stages and session evidence** by identifying the module/action and target, checking current restrictions, retaining a manual baseline, and preserving session evidence.
- **Command drill:** Review supported output formats; payload choice must match lab OS, architecture, and transport.

  ```bash
  msfvenom --list formats
  ```

- **IppSec:** [Jerry — shell and session context](https://youtu.be/PJeBIey8gc4?t=770). Attempt the course exercise first; this retired HTB segment is an optional reasoning example, not an exam recipe.
- **Quiz:** [Day 54: five-question quiz](05-daily-quiz.md#day-54).
### Day 55

**Resource scripts and automation boundaries**

- [ ] **Day 55 — Resource scripts and automation boundaries** — **3 h**
- **Do:** Complete the relevant course-framework exercise for **Resource scripts and automation boundaries**. Review the module type and action, identify the single assigned lab target, compare with manual evidence, and follow current exam restrictions.
- **Read:** [Metasploit boundaries](lessons/15-metasploit.md) and [tool policy](../playbook/05-tool-index.md).
- **Objective:** Inspect a resource script action-by-action and document what it would execute before lab use.
- **Key skills:** Demonstrate **Resource scripts and automation boundaries** by identifying the module/action and target, checking current restrictions, retaining a manual baseline, and preserving session evidence.
- **Command drill:** Inspect resource-script behavior before using it; automation must stay within the authorized lab target.

  ```bash
  msfconsole -q -x "help resource; exit"
  ```

- **IppSec:** [Jerry — shell and session context](https://youtu.be/PJeBIey8gc4?t=770). Attempt the course exercise first; this retired HTB segment is an optional reasoning example, not an exam recipe.
- **Quiz:** [Day 55: five-question quiz](05-daily-quiz.md#day-55).
### Day 56

**Compare manual and framework evidence**

- [ ] **Day 56 — Compare manual and framework evidence** — **2 h**
- **Do:** Complete the relevant course-framework exercise for **Compare manual and framework evidence**. Review the module type and action, identify the single assigned lab target, compare with manual evidence, and follow current exam restrictions.
- **Read:** [Metasploit boundaries](lessons/15-metasploit.md) and [tool policy](../playbook/05-tool-index.md).
- **Objective:** Compare manual and framework evidence and explain any mismatch before concluding.
- **Key skills:** Demonstrate **Compare manual and framework evidence** by identifying the module/action and target, checking current restrictions, retaining a manual baseline, and preserving session evidence.
- **Command drill:** Compare reproducible manual service evidence with framework output instead of assuming either is conclusive.

  ```bash
  nmap -Pn -n -sV -p "$PORT" -oN evidence/service.txt "$TARGET"
  ```

- **IppSec:** [Jerry — shell and session context](https://youtu.be/PJeBIey8gc4?t=770). Attempt the course exercise first; this retired HTB segment is an optional reasoning example, not an exam recipe.
- **Quiz:** [Day 56: five-question quiz](05-daily-quiz.md#day-56).

## Week 9 (Days 57-63): AD enumeration and authentication

OffSec estimates about **16 hours** this week. Focus: domain context, LDAP/SMB/RPC, and identity-specific enumeration. These estimates can vary; use the official course plan and current exam guide as authoritative.
### Day 57

**Establish domain and host context**

- [ ] **Day 57 — Establish domain and host context** — **2.5 h**
- **Do:** Complete the assigned AD lab for **Establish domain and host context**. Record domain, host, identity, query/action, result, and evidence for each transition; re-enumerate when access changes.
- **Read:** [Active Directory](lessons/10-ad.md) and [AD stage](../playbook/stages/06-active-directory-and-transitions.md).
- **Objective:** Record domain, host, resolver/DC, and current identity from authorized lab evidence.
- **Key skills:** Demonstrate **Establish domain and host context** by recording the acting identity and domain context, supporting each relationship with evidence, validating one justified transition, and re-enumerating afterward.
- **Command drill:** Start with one assigned lab host and a non-authenticated protocol check; record domain/host facts.

  ```bash
  nxc smb "$TARGET"
  ```

- **IppSec:** [Forest — LDAP enumeration](https://youtu.be/H9FcE_FMZio?t=340). Attempt the course exercise first; this retired HTB segment is an optional reasoning example, not an exam recipe.
- **Quiz:** [Day 57: five-question quiz](05-daily-quiz.md#day-57).
### Day 58

**LDAP and RootDSE**

- [ ] **Day 58 — LDAP and RootDSE** — **2.5 h**
- **Do:** Complete the assigned AD lab for **LDAP and RootDSE**. Record domain, host, identity, query/action, result, and evidence for each transition; re-enumerate when access changes.
- **Read:** [Active Directory](lessons/10-ad.md) and [AD stage](../playbook/stages/06-active-directory-and-transitions.md).
- **Objective:** Query RootDSE and record naming context/server identity for a precise next LDAP query.
- **Key skills:** Demonstrate **LDAP and RootDSE** by recording the acting identity and domain context, supporting each relationship with evidence, validating one justified transition, and re-enumerating afterward.
- **Command drill:** RootDSE can establish naming context and server identity before scoped directory queries.

  ```bash
  ldapsearch -x -H "ldap://$DC" -s base -b "" defaultNamingContext dnsHostName
  ```

- **IppSec:** [Forest — LDAP enumeration](https://youtu.be/H9FcE_FMZio?t=340). Attempt the course exercise first; this retired HTB segment is an optional reasoning example, not an exam recipe.
- **Quiz:** [Day 58: five-question quiz](05-daily-quiz.md#day-58).
### Day 59

**SMB shares and access context**

- [ ] **Day 59 — SMB shares and access context** — **2.5 h**
- **Do:** Complete the assigned AD lab for **SMB shares and access context**. Record domain, host, identity, query/action, result, and evidence for each transition; re-enumerate when access changes.
- **Read:** [Active Directory](lessons/10-ad.md) and [AD stage](../playbook/stages/06-active-directory-and-transitions.md).
- **Objective:** Record share listing and read behavior for one identity, separating denial from absence.
- **Key skills:** Demonstrate **SMB shares and access context** by recording the acting identity and domain context, supporting each relationship with evidence, validating one justified transition, and re-enumerating afterward.
- **Command drill:** Test anonymous share listing once; denial does not establish authenticated access behavior.

  ```bash
  smbclient -N -L "//$TARGET"
  ```

- **IppSec:** [Active — SMB share enumeration](https://youtu.be/jUc1J31DNdw?t=395). Attempt the course exercise first; this retired HTB segment is an optional reasoning example, not an exam recipe.
- **Quiz:** [Day 59: five-question quiz](05-daily-quiz.md#day-59).
### Day 60

**RPC, users, groups, and domain facts**

- [ ] **Day 60 — RPC, users, groups, and domain facts** — **2.5 h**
- **Do:** Complete the assigned AD lab for **RPC, users, groups, and domain facts**. Record domain, host, identity, query/action, result, and evidence for each transition; re-enumerate when access changes.
- **Read:** [Active Directory](lessons/10-ad.md) and [AD stage](../playbook/stages/06-active-directory-and-transitions.md).
- **Objective:** Run bounded RPC checks and record which domain/user/group facts they establish.
- **Key skills:** Demonstrate **RPC, users, groups, and domain facts** by recording the acting identity and domain context, supporting each relationship with evidence, validating one justified transition, and re-enumerating afterward.
- **Command drill:** Use a bounded RPC query to collect domain facts where anonymous access is allowed.

  ```bash
  rpcclient -N -U "" "$TARGET" -c querydominfo
  ```

- **IppSec:** [Forest — RPC user enumeration](https://youtu.be/H9FcE_FMZio?t=1320). Attempt the course exercise first; this retired HTB segment is an optional reasoning example, not an exam recipe.
- **Quiz:** [Day 60: five-question quiz](05-daily-quiz.md#day-60).
### Day 61

**Kerberos authentication and SPNs**

- [ ] **Day 61 — Kerberos authentication and SPNs** — **2.5 h**
- **Do:** Complete the assigned AD lab for **Kerberos authentication and SPNs**. Record domain, host, identity, query/action, result, and evidence for each transition; re-enumerate when access changes.
- **Read:** [Active Directory](lessons/10-ad.md) and [AD stage](../playbook/stages/06-active-directory-and-transitions.md).
- **Objective:** Distinguish AS-REP and service-ticket concepts and document what each artifact enables offline.
- **Key skills:** Demonstrate **Kerberos authentication and SPNs** by recording the acting identity and domain context, supporting each relationship with evidence, validating one justified transition, and re-enumerating afterward.
- **Command drill:** Review options first; Kerberos ticket requests require authorized lab scope and an evidence-based identity.

  ```bash
  impacket-GetUserSPNs -h
  ```

- **IppSec:** [Forest — Kerberos ticket and credential context](https://youtu.be/H9FcE_FMZio?t=1770). Attempt the course exercise first; this retired HTB segment is an optional reasoning example, not an exam recipe.
- **Quiz:** [Day 61: five-question quiz](05-daily-quiz.md#day-61).
### Day 62

**BloodHound data collection and graph reading**

- [ ] **Day 62 — BloodHound data collection and graph reading** — **2.5 h**
- **Do:** Complete the assigned AD lab for **BloodHound data collection and graph reading**. Record domain, host, identity, query/action, result, and evidence for each transition; re-enumerate when access changes.
- **Read:** [Active Directory](lessons/10-ad.md) and [AD stage](../playbook/stages/06-active-directory-and-transitions.md).
- **Objective:** Collect/read lab graph data and verify one proposed edge against its underlying evidence.
- **Key skills:** Demonstrate **BloodHound data collection and graph reading** by recording the acting identity and domain context, supporting each relationship with evidence, validating one justified transition, and re-enumerating afterward.
- **Command drill:** Check collection options and output location before collecting data from the assigned lab domain.

  ```bash
  bloodhound-python -h
  ```

- **IppSec:** [Forest — BloodHound collection and graph analysis](https://youtu.be/H9FcE_FMZio?t=2660). Attempt the course exercise first; this retired HTB segment is an optional reasoning example, not an exam recipe.
- **Quiz:** [Day 62: five-question quiz](05-daily-quiz.md#day-62).
### Day 63

**AD review and identity-specific re-enumeration**

- [ ] **Day 63 — AD review and identity-specific re-enumeration** — **1 h**
- **Do:** Complete the assigned AD lab for **AD review and identity-specific re-enumeration**. Record domain, host, identity, query/action, result, and evidence for each transition; re-enumerate when access changes.
- **Read:** [Active Directory](lessons/10-ad.md) and [AD stage](../playbook/stages/06-active-directory-and-transitions.md).
- **Objective:** Repeat the relevant enumeration with one changed identity and compare results.
- **Key skills:** Demonstrate **AD review and identity-specific re-enumeration** by recording the acting identity and domain context, supporting each relationship with evidence, validating one justified transition, and re-enumerating afterward.
- **Command drill:** Use only a known credential and one justified lab host; avoid broad guessing or spraying.

  ```bash
  nxc smb "$TARGET" -u "$USER" -p "$PASSWORD"
  ```

- **IppSec:** [Active — SMB share enumeration](https://youtu.be/jUc1J31DNdw?t=395). Attempt the course exercise first; this retired HTB segment is an optional reasoning example, not an exam recipe.
- **Quiz:** [Day 63: five-question quiz](05-daily-quiz.md#day-63).

## Week 10 (Days 64-70): AD lateral movement and post-exploitation

OffSec estimates about **20 hours** this week. Focus: evidence-backed identity transitions and cleanup. These estimates can vary; use the official course plan and current exam guide as authoritative.
### Day 64

**Build an AD dependency graph**

- [ ] **Day 64 — Build an AD dependency graph** — **3 h**
- **Do:** Complete the assigned AD lab for **Build an AD dependency graph**. Record domain, host, identity, query/action, result, and evidence for each transition; re-enumerate when access changes.
- **Read:** [Active Directory](lessons/10-ad.md) and [AD stage](../playbook/stages/06-active-directory-and-transitions.md).
- **Objective:** Draw one AD dependency chain with evidence and confidence attached to every edge.
- **Key skills:** Demonstrate **Build an AD dependency graph** by recording the acting identity and domain context, supporting each relationship with evidence, validating one justified transition, and re-enumerating afterward.
- **Command drill:** Represent one observed relationship with evidence and identity before inferring a path.

  ```bash
  printf "%s -> %s: evidence, identity, result\n" "$SOURCE" "$DEST"
  ```

- **IppSec:** [Forest — BloodHound collection and graph analysis](https://youtu.be/H9FcE_FMZio?t=2660). Attempt the course exercise first; this retired HTB segment is an optional reasoning example, not an exam recipe.
- **Quiz:** [Day 64: five-question quiz](05-daily-quiz.md#day-64).
### Day 65

**Recheck one known credential on one host**

- [ ] **Day 65 — Recheck one known credential on one host** — **3 h**
- **Do:** Complete the assigned AD lab for **Recheck one known credential on one host**. Record domain, host, identity, query/action, result, and evidence for each transition; re-enumerate when access changes.
- **Read:** [Active Directory](lessons/10-ad.md) and [AD stage](../playbook/stages/06-active-directory-and-transitions.md).
- **Objective:** Test one already known credential against one evidence-backed host and record authentication only.
- **Key skills:** Demonstrate **Recheck one known credential on one host** by recording the acting identity and domain context, supporting each relationship with evidence, validating one justified transition, and re-enumerating afterward.
- **Command drill:** Validate one known lab credential against one evidence-backed host; protect it from shell history.

  ```bash
  nxc smb "$TARGET" -u "$USER" -p "$PASSWORD"
  ```

- **IppSec:** [Forest — Kerberos ticket and credential context](https://youtu.be/H9FcE_FMZio?t=1770). Attempt the course exercise first; this retired HTB segment is an optional reasoning example, not an exam recipe.
- **Quiz:** [Day 65: five-question quiz](05-daily-quiz.md#day-65).
### Day 66

**WinRM, WMI, and remote-session conditions**

- [ ] **Day 66 — WinRM, WMI, and remote-session conditions** — **3 h**
- **Do:** Complete the assigned AD lab for **WinRM, WMI, and remote-session conditions**. Record domain, host, identity, query/action, result, and evidence for each transition; re-enumerate when access changes.
- **Read:** [Active Directory](lessons/10-ad.md) and [AD stage](../playbook/stages/06-active-directory-and-transitions.md).
- **Objective:** Separate authentication, remote command execution, and shell privilege for one service.
- **Key skills:** Demonstrate **WinRM, WMI, and remote-session conditions** by recording the acting identity and domain context, supporting each relationship with evidence, validating one justified transition, and re-enumerating afterward.
- **Command drill:** Check the installed client syntax and authentication requirements before using an authorized lab account.

  ```bash
  evil-winrm -h
  ```

- **IppSec:** [Forest — remote session and identity context](https://youtu.be/H9FcE_FMZio?t=2180). Attempt the course exercise first; this retired HTB segment is an optional reasoning example, not an exam recipe.
- **Quiz:** [Day 66: five-question quiz](05-daily-quiz.md#day-66).
### Day 67

**Lateral movement with an evidence-backed path**

- [ ] **Day 67 — Lateral movement with an evidence-backed path** — **3 h**
- **Do:** Complete the assigned AD lab for **Lateral movement with an evidence-backed path**. Record domain, host, identity, query/action, result, and evidence for each transition; re-enumerate when access changes.
- **Read:** [Active Directory](lessons/10-ad.md) and [AD stage](../playbook/stages/06-active-directory-and-transitions.md).
- **Objective:** Document one justified lateral transition from source identity through target result.
- **Key skills:** Demonstrate **Lateral movement with an evidence-backed path** by recording the acting identity and domain context, supporting each relationship with evidence, validating one justified transition, and re-enumerating afterward.
- **Command drill:** Test the specific supported service on one justified lab host; authentication is not proof of remote execution.

  ```bash
  nxc smb "$TARGET" -u "$USER" -p "$PASSWORD"
  ```

- **IppSec:** [Forest — remote session and identity context](https://youtu.be/H9FcE_FMZio?t=2180). Attempt the course exercise first; this retired HTB segment is an optional reasoning example, not an exam recipe.
- **Quiz:** [Day 67: five-question quiz](05-daily-quiz.md#day-67).
### Day 68

**Re-enumerate after access changes**

- [ ] **Day 68 — Re-enumerate after access changes** — **3 h**
- **Do:** Complete the assigned AD lab for **Re-enumerate after access changes**. Record domain, host, identity, query/action, result, and evidence for each transition; re-enumerate when access changes.
- **Read:** [Active Directory](lessons/10-ad.md) and [AD stage](../playbook/stages/06-active-directory-and-transitions.md).
- **Objective:** Run host/domain checks again after a transition and record newly visible facts.
- **Key skills:** Demonstrate **Re-enumerate after access changes** by recording the acting identity and domain context, supporting each relationship with evidence, validating one justified transition, and re-enumerating afterward.
- **Command drill:** Re-enumerate effective identity and host after an access transition before choosing the next step.

  ```cmd
  whoami /all & hostname
  ```

- **IppSec:** [Forest — remote session and identity context](https://youtu.be/H9FcE_FMZio?t=2180). Attempt the course exercise first; this retired HTB segment is an optional reasoning example, not an exam recipe.
- **Quiz:** [Day 68: five-question quiz](05-daily-quiz.md#day-68).
### Day 69

**Domain-controller path and proof**

- [ ] **Day 69 — Domain-controller path and proof** — **3 h**
- **Do:** Complete the assigned AD lab for **Domain-controller path and proof**. Record domain, host, identity, query/action, result, and evidence for each transition; re-enumerate when access changes.
- **Read:** [Active Directory](lessons/10-ad.md) and [AD stage](../playbook/stages/06-active-directory-and-transitions.md).
- **Objective:** Prove one authorized path to the assigned domain objective and capture required context.
- **Key skills:** Demonstrate **Domain-controller path and proof** by recording the acting identity and domain context, supporting each relationship with evidence, validating one justified transition, and re-enumerating afterward.
- **Command drill:** Use only in the assigned lab domain and verify the discovered controller against scope before further testing.

  ```powershell
  Get-ADDomainController -Filter *
  ```

- **IppSec:** [Forest — domain path and proof context](https://youtu.be/H9FcE_FMZio?t=3750). Attempt the course exercise first; this retired HTB segment is an optional reasoning example, not an exam recipe.
- **Quiz:** [Day 69: five-question quiz](05-daily-quiz.md#day-69).
### Day 70

**AD cleanup and weekly report**

- [ ] **Day 70 — AD cleanup and weekly report** — **2 h**
- **Do:** Complete the assigned AD lab for **AD cleanup and weekly report**. Record domain, host, identity, query/action, result, and evidence for each transition; re-enumerate when access changes.
- **Read:** [Active Directory](lessons/10-ad.md) and [AD stage](../playbook/stages/06-active-directory-and-transitions.md).
- **Objective:** Remove lab-only routes/files and document the cleanup checks performed.
- **Key skills:** Demonstrate **AD cleanup and weekly report** by recording the acting identity and domain context, supporting each relationship with evidence, validating one justified transition, and re-enumerating afterward.
- **Command drill:** Record host and identity context, remove lab-only forwarding artifacts, and document what cleanup was verified.

  ```cmd
  ipconfig /all & whoami /all
  ```

- **IppSec:** [Forest — domain path and proof context](https://youtu.be/H9FcE_FMZio?t=3750). Attempt the course exercise first; this retired HTB segment is an optional reasoning example, not an exam recipe.
- **Quiz:** [Day 70: five-question quiz](05-daily-quiz.md#day-70).

## Week 11 (Days 71-77): assembling the pieces

OffSec estimates about **20 hours** this week. Focus: complete timed workflow, proof, and report practice. These estimates can vary; use the official course plan and current exam guide as authoritative.
### Day 71

**Full assessment setup and target board**

- [ ] **Day 71 — Full assessment setup and target board** — **3 h**
- **Do:** Run the assigned timed practice task for **Full assessment setup and target board**. Start the clock and logger, follow the target board, record each decision, park leads at the checkpoint, capture proof, then debrief and update gaps.
- **Read:** [exam practice](lessons/12-exam-practice.md), [workflow](lessons/01-workflow.md), and [readiness rubric](../labs/capstones/01-readiness-rubric.md).
- **Objective:** Prepare a target board, private workspace, time plan, clock, and evidence folders before the mock.
- **Key skills:** Demonstrate **Full assessment setup and target board** under a timebox; keep the target board and evidence current, park stalled leads with a next action, capture proof, and report only validated results.
- **Command drill:** Confirm local time and synchronize your workspace, target board, evidence paths, and exam clock.

  ```bash
  date -Is; timedatectl status
  ```

- **IppSec:** [Bank — scoped recon and Nmap](https://youtu.be/JRPWFSzFaG0?t=39). Attempt the course exercise first; this retired HTB segment is an optional reasoning example, not an exam recipe.
- **Quiz:** [Day 71: five-question quiz](05-daily-quiz.md#day-71).
### Day 72

**Initial scan and service follow-up**

- [ ] **Day 72 — Initial scan and service follow-up** — **3 h**
- **Do:** Run the assigned timed practice task for **Initial scan and service follow-up**. Start the clock and logger, follow the target board, record each decision, park leads at the checkpoint, capture proof, then debrief and update gaps.
- **Read:** [exam practice](lessons/12-exam-practice.md), [workflow](lessons/01-workflow.md), and [readiness rubric](../labs/capstones/01-readiness-rubric.md).
- **Objective:** Produce a first service inventory from a careful scan of one assigned target.
- **Key skills:** Demonstrate **Initial scan and service follow-up** under a timebox; keep the target board and evidence current, park stalled leads with a next action, capture proof, and report only validated results.
- **Command drill:** Start with a careful scan of one assigned target and preserve its raw output.

  ```bash
  nmap -Pn -n --top-ports 1000 --reason -oA "$HOSTDIR/top1000" "$TARGET"
  ```

- **IppSec:** [Bank — scoped recon and Nmap](https://youtu.be/JRPWFSzFaG0?t=39). Attempt the course exercise first; this retired HTB segment is an optional reasoning example, not an exam recipe.
- **Quiz:** [Day 72: five-question quiz](05-daily-quiz.md#day-72).
### Day 73

**Hypothesis, validation, and parking rule**

- [ ] **Day 73 — Hypothesis, validation, and parking rule** — **3 h**
- **Do:** Run the assigned timed practice task for **Hypothesis, validation, and parking rule**. Start the clock and logger, follow the target board, record each decision, park leads at the checkpoint, capture proof, then debrief and update gaps.
- **Read:** [exam practice](lessons/12-exam-practice.md), [workflow](lessons/01-workflow.md), and [readiness rubric](../labs/capstones/01-readiness-rubric.md).
- **Objective:** Write one hypothesis with evidence, preconditions, smallest test, expected result, and stop time.
- **Key skills:** Demonstrate **Hypothesis, validation, and parking rule** under a timebox; keep the target board and evidence current, park stalled leads with a next action, capture proof, and report only validated results.
- **Command drill:** Separate a confirmed observation from a hypothesis and define one test that can distinguish it.

  ```bash
  printf "Observed: ...\nHypothesis: ...\nNext test: ...\n"
  ```

- **IppSec:** [Bank — scoped recon and Nmap](https://youtu.be/JRPWFSzFaG0?t=39). Attempt the course exercise first; this retired HTB segment is an optional reasoning example, not an exam recipe.
- **Quiz:** [Day 73: five-question quiz](05-daily-quiz.md#day-73).
### Day 74

**Initial access and local enumeration**

- [ ] **Day 74 — Initial access and local enumeration** — **3 h**
- **Do:** Run the assigned timed practice task for **Initial access and local enumeration**. Start the clock and logger, follow the target board, record each decision, park leads at the checkpoint, capture proof, then debrief and update gaps.
- **Read:** [exam practice](lessons/12-exam-practice.md), [workflow](lessons/01-workflow.md), and [readiness rubric](../labs/capstones/01-readiness-rubric.md).
- **Objective:** Capture initial shell identity and host context before choosing local enumeration.
- **Key skills:** Demonstrate **Initial access and local enumeration** under a timebox; keep the target board and evidence current, park stalled leads with a next action, capture proof, and report only validated results.
- **Command drill:** After access, establish shell identity and host context before local privilege enumeration.

  ```bash
  id; hostname; pwd
  ```

- **IppSec:** [Nibbles — Linux shell and local context](https://youtu.be/s_0GcRGv6Ds?t=1493). Attempt the course exercise first; this retired HTB segment is an optional reasoning example, not an exam recipe.
- **Quiz:** [Day 74: five-question quiz](05-daily-quiz.md#day-74).
### Day 75

**Revisit and prove the escalation path**

- [ ] **Day 75 — Revisit and prove the escalation path** — **3 h**
- **Do:** Run the assigned timed practice task for **Revisit and prove the escalation path**. Start the clock and logger, follow the target board, record each decision, park leads at the checkpoint, capture proof, then debrief and update gaps.
- **Read:** [exam practice](lessons/12-exam-practice.md), [workflow](lessons/01-workflow.md), and [readiness rubric](../labs/capstones/01-readiness-rubric.md).
- **Objective:** Reproduce one escalation path and verify the resulting effective identity.
- **Key skills:** Demonstrate **Revisit and prove the escalation path** under a timebox; keep the target board and evidence current, park stalled leads with a next action, capture proof, and report only validated results.
- **Command drill:** Validate the exact privilege path and effective identity instead of inferring success from a command response.

  ```bash
  sudo -l; id
  ```

- **IppSec:** [Nibbles — Linux shell and local context](https://youtu.be/s_0GcRGv6Ds?t=1493). Attempt the course exercise first; this retired HTB segment is an optional reasoning example, not an exam recipe.
- **Quiz:** [Day 75: five-question quiz](05-daily-quiz.md#day-75).
### Day 76

**Report while evidence is fresh**

- [ ] **Day 76 — Report while evidence is fresh** — **3 h**
- **Do:** Run the assigned timed practice task for **Report while evidence is fresh**. Start the clock and logger, follow the target board, record each decision, park leads at the checkpoint, capture proof, then debrief and update gaps.
- **Read:** [exam practice](lessons/12-exam-practice.md), [workflow](lessons/01-workflow.md), and [readiness rubric](../labs/capstones/01-readiness-rubric.md).
- **Objective:** Draft one finding from current evidence while the test context is fresh.
- **Key skills:** Demonstrate **Report while evidence is fresh** under a timebox; keep the target board and evidence current, park stalled leads with a next action, capture proof, and report only validated results.
- **Command drill:** Keep timestamps and evidence paths tied to the report while the test is fresh.

  ```bash
  date -Is; find "$HOSTDIR" -type f -printf "%TY-%Tm-%TdT%TH:%TM %p\n"
  ```

- **IppSec:** [Nibbles — complete retired-machine workflow](https://youtu.be/s_0GcRGv6Ds). Attempt the course exercise first; this retired HTB segment is an optional reasoning example, not an exam recipe.
- **Quiz:** [Day 76: five-question quiz](05-daily-quiz.md#day-76).
### Day 77

**Unhinted retest and gap review**

- [ ] **Day 77 — Unhinted retest and gap review** — **2 h**
- **Do:** Run the assigned timed practice task for **Unhinted retest and gap review**. Start the clock and logger, follow the target board, record each decision, park leads at the checkpoint, capture proof, then debrief and update gaps.
- **Read:** [exam practice](lessons/12-exam-practice.md), [workflow](lessons/01-workflow.md), and [readiness rubric](../labs/capstones/01-readiness-rubric.md).
- **Objective:** Repeat one target workflow without hints and list the remaining knowledge gaps.
- **Key skills:** Demonstrate **Unhinted retest and gap review** under a timebox; keep the target board and evidence current, park stalled leads with a next action, capture proof, and report only validated results.
- **Command drill:** Review your own notes and evidence for missing context before an unhinted retest.

  ```bash
  git diff --check
  ```

- **IppSec:** [Nibbles — complete retired-machine workflow](https://youtu.be/s_0GcRGv6Ds). Attempt the course exercise first; this retired HTB segment is an optional reasoning example, not an exam recipe.
- **Quiz:** [Day 77: five-question quiz](05-daily-quiz.md#day-77).

## Week 12 (Days 78-84): timed OSCP-grade challenge

OffSec estimates about **20 hours** this week. Focus: policy check, mock practice, proof, report, and debrief. These estimates can vary; use the official course plan and current exam guide as authoritative.
### Day 78

**Mock preparation and policy check**

- [ ] **Day 78 — Mock preparation and policy check** — **3 h**
- **Do:** Run the assigned timed practice task for **Mock preparation and policy check**. Start the clock and logger, follow the target board, record each decision, park leads at the checkpoint, capture proof, then debrief and update gaps.
- **Read:** [exam practice](lessons/12-exam-practice.md), [workflow](lessons/01-workflow.md), and [readiness rubric](../labs/capstones/01-readiness-rubric.md).
- **Objective:** Verify mock scope, time plan, logger, workstation, policy, and report workspace.
- **Key skills:** Demonstrate **Mock preparation and policy check** under a timebox; keep the target board and evidence current, park stalled leads with a next action, capture proof, and report only validated results.
- **Command drill:** Check readiness, scope, tooling, time plan, and reporting setup before the timed practice.

  ```bash
  python3 study/scripts/progress.py report
  ```

- **IppSec:** [Nibbles — complete retired-machine workflow](https://youtu.be/s_0GcRGv6Ds). Attempt the course exercise first; this retired HTB segment is an optional reasoning example, not an exam recipe.
- **Quiz:** [Day 78: five-question quiz](05-daily-quiz.md#day-78).
### Day 79

**Timed challenge: plan and initial recon**

- [ ] **Day 79 — Timed challenge: plan and initial recon** — **3 h**
- **Do:** Run the assigned timed practice task for **Timed challenge: plan and initial recon**. Start the clock and logger, follow the target board, record each decision, park leads at the checkpoint, capture proof, then debrief and update gaps.
- **Read:** [exam practice](lessons/12-exam-practice.md), [workflow](lessons/01-workflow.md), and [readiness rubric](../labs/capstones/01-readiness-rubric.md).
- **Objective:** Complete mock setup and first recon within the planned checkpoint and record parked leads.
- **Key skills:** Demonstrate **Timed challenge: plan and initial recon** under a timebox; keep the target board and evidence current, park stalled leads with a next action, capture proof, and report only validated results.
- **Command drill:** Run a bounded first pass on the assigned mock target and begin the time log.

  ```bash
  nmap -Pn -n --top-ports 1000 --reason -oA "$HOSTDIR/recon" "$TARGET"
  ```

- **IppSec:** [Nibbles — complete retired-machine workflow](https://youtu.be/s_0GcRGv6Ds). Watch only after the timed mock has ended.
- **Quiz:** [Day 79: five-question quiz](05-daily-quiz.md#day-79).
### Day 80

**Timed challenge: enumeration and exploitation**

- [ ] **Day 80 — Timed challenge: enumeration and exploitation** — **3 h**
- **Do:** Run the assigned timed practice task for **Timed challenge: enumeration and exploitation**. Start the clock and logger, follow the target board, record each decision, park leads at the checkpoint, capture proof, then debrief and update gaps.
- **Read:** [exam practice](lessons/12-exam-practice.md), [workflow](lessons/01-workflow.md), and [readiness rubric](../labs/capstones/01-readiness-rubric.md).
- **Objective:** Enumerate observed services and validate only the highest-evidence access path.
- **Key skills:** Demonstrate **Timed challenge: enumeration and exploitation** under a timebox; keep the target board and evidence current, park stalled leads with a next action, capture proof, and report only validated results.
- **Command drill:** Turn observed ports into focused service questions; avoid expanding beyond the mock scope.

  ```bash
  nmap -Pn -n -sV -p "$PORTS" -oA "$HOSTDIR/services" "$TARGET"
  ```

- **IppSec:** [Nibbles — complete retired-machine workflow](https://youtu.be/s_0GcRGv6Ds). Watch only after the timed mock has ended.
- **Quiz:** [Day 80: five-question quiz](05-daily-quiz.md#day-80).
### Day 81

**Timed challenge: local enumeration and privilege**

- [ ] **Day 81 — Timed challenge: local enumeration and privilege** — **3 h**
- **Do:** Run the assigned timed practice task for **Timed challenge: local enumeration and privilege**. Start the clock and logger, follow the target board, record each decision, park leads at the checkpoint, capture proof, then debrief and update gaps.
- **Read:** [exam practice](lessons/12-exam-practice.md), [workflow](lessons/01-workflow.md), and [readiness rubric](../labs/capstones/01-readiness-rubric.md).
- **Objective:** Record local identity, enumerate relevant privilege surfaces, and validate one path.
- **Key skills:** Demonstrate **Timed challenge: local enumeration and privilege** under a timebox; keep the target board and evidence current, park stalled leads with a next action, capture proof, and report only validated results.
- **Command drill:** Record the shell context and current effective privileges before testing a local escalation hypothesis.

  ```cmd
  whoami /all
  ```

- **IppSec:** [Nibbles — complete retired-machine workflow](https://youtu.be/s_0GcRGv6Ds). Watch only after the timed mock has ended.
- **Quiz:** [Day 81: five-question quiz](05-daily-quiz.md#day-81).
### Day 82

**Timed challenge: AD transitions and proof**

- [ ] **Day 82 — Timed challenge: AD transitions and proof** — **3 h**
- **Do:** Run the assigned timed practice task for **Timed challenge: AD transitions and proof**. Start the clock and logger, follow the target board, record each decision, park leads at the checkpoint, capture proof, then debrief and update gaps.
- **Read:** [exam practice](lessons/12-exam-practice.md), [workflow](lessons/01-workflow.md), and [readiness rubric](../labs/capstones/01-readiness-rubric.md).
- **Objective:** Record each AD transition’s source, identity, evidence, destination, and proof.
- **Key skills:** Demonstrate **Timed challenge: AD transitions and proof** under a timebox; keep the target board and evidence current, park stalled leads with a next action, capture proof, and report only validated results.
- **Command drill:** Record the AD host and identity context before documenting a transition or proof.

  ```cmd
  ipconfig /all & whoami /all
  ```

- **IppSec:** [Nibbles — complete retired-machine workflow](https://youtu.be/s_0GcRGv6Ds). Watch only after the timed mock has ended.
- **Quiz:** [Day 82: five-question quiz](05-daily-quiz.md#day-82).
### Day 83

**Finish the mock and stop at the time limit**

- [ ] **Day 83 — Finish the mock and stop at the time limit** — **3 h**
- **Do:** Run the assigned timed practice task for **Finish the mock and stop at the time limit**. Start the clock and logger, follow the target board, record each decision, park leads at the checkpoint, capture proof, then debrief and update gaps.
- **Read:** [exam practice](lessons/12-exam-practice.md), [workflow](lessons/01-workflow.md), and [readiness rubric](../labs/capstones/01-readiness-rubric.md).
- **Objective:** Stop at the mock limit, inventory evidence, and label unresolved leads honestly.
- **Key skills:** Demonstrate **Finish the mock and stop at the time limit** under a timebox; keep the target board and evidence current, park stalled leads with a next action, capture proof, and report only validated results.
- **Command drill:** Stop at the planned time and inventory evidence before writing the debrief.

  ```bash
  date -Is; find "$HOSTDIR" -type f -printf "%TY-%Tm-%TdT%TH:%TM %p\n"
  ```

- **IppSec:** [Nibbles — complete retired-machine workflow](https://youtu.be/s_0GcRGv6Ds). Watch only after the timed mock has ended.
- **Quiz:** [Day 83: five-question quiz](05-daily-quiz.md#day-83).
### Day 84

**Report review and mock debrief**

- [ ] **Day 84 — Report review and mock debrief** — **2 h**
- **Do:** Run the assigned timed practice task for **Report review and mock debrief**. Start the clock and logger, follow the target board, record each decision, park leads at the checkpoint, capture proof, then debrief and update gaps.
- **Read:** [exam practice](lessons/12-exam-practice.md), [workflow](lessons/01-workflow.md), and [readiness rubric](../labs/capstones/01-readiness-rubric.md).
- **Objective:** Review the report against proof requirements and produce a prioritized debrief.
- **Key skills:** Demonstrate **Report review and mock debrief** under a timebox; keep the target board and evidence current, park stalled leads with a next action, capture proof, and report only validated results.
- **Command drill:** Check the local report validator interface, then review required proof and narrative manually.

  ```bash
  python3 playbook/scripts/validate_report.py --help
  ```

- **IppSec:** [Forest — domain path and proof context](https://youtu.be/H9FcE_FMZio?t=3750). Attempt the course exercise first; this retired HTB segment is an optional reasoning example, not an exam recipe.
- **Quiz:** [Day 84: five-question quiz](05-daily-quiz.md#day-84).

## Days 85-90: catch-up and taper

These six days are flexible buffer time. Use the progress report and readiness rubric to pick the highest-impact gaps, repeat work without hints, rehearse reporting, and keep the final day light. Extend the plan if practical skills remain unproven.
### Day 85

**Repair the largest practical gap**

- [ ] **Day 85 — Repair the largest practical gap** — **3 h**
- **Do:** Run the assigned timed practice task for **Repair the largest practical gap**. Start the clock and logger, follow the target board, record each decision, park leads at the checkpoint, capture proof, then debrief and update gaps.
- **Read:** [exam practice](lessons/12-exam-practice.md), [workflow](lessons/01-workflow.md), and [readiness rubric](../labs/capstones/01-readiness-rubric.md).
- **Objective:** Repair the highest-impact practical gap with an unaided fresh lab retest.
- **Key skills:** Demonstrate **Repair the largest practical gap** under a timebox; keep the target board and evidence current, park stalled leads with a next action, capture proof, and report only validated results.
- **Command drill:** Use flagged quiz results and practical gaps to choose one specific repair task.

  ```bash
  python3 study/scripts/progress.py report
  ```

- **IppSec:** [Nibbles — complete retired-machine workflow](https://youtu.be/s_0GcRGv6Ds). Attempt the exercise first; use this retired HTB segment only for post-attempt review.
- **Quiz:** [Day 85: five-question quiz](05-daily-quiz.md#day-85).
### Day 86

**Repair the next practical gap**

- [ ] **Day 86 — Repair the next practical gap** — **3 h**
- **Do:** Run the assigned timed practice task for **Repair the next practical gap**. Start the clock and logger, follow the target board, record each decision, park leads at the checkpoint, capture proof, then debrief and update gaps.
- **Read:** [exam practice](lessons/12-exam-practice.md), [workflow](lessons/01-workflow.md), and [readiness rubric](../labs/capstones/01-readiness-rubric.md).
- **Objective:** Repair the next evidence-backed gap and update the relevant reusable note.
- **Key skills:** Demonstrate **Repair the next practical gap** under a timebox; keep the target board and evidence current, park stalled leads with a next action, capture proof, and report only validated results.
- **Command drill:** Compare practical evidence and quiz misses to identify the next focused gap.

  ```bash
  python3 study/scripts/progress.py report
  ```

- **IppSec:** [Nibbles — complete retired-machine workflow](https://youtu.be/s_0GcRGv6Ds). Attempt the exercise first; use this retired HTB segment only for post-attempt review.
- **Quiz:** [Day 86: five-question quiz](05-daily-quiz.md#day-86).
### Day 87

**Rehearse a standalone timebox**

- [ ] **Day 87 — Rehearse a standalone timebox** — **3 h**
- **Do:** Run the assigned timed practice task for **Rehearse a standalone timebox**. Start the clock and logger, follow the target board, record each decision, park leads at the checkpoint, capture proof, then debrief and update gaps.
- **Read:** [exam practice](lessons/12-exam-practice.md), [workflow](lessons/01-workflow.md), and [readiness rubric](../labs/capstones/01-readiness-rubric.md).
- **Objective:** Complete one standalone timebox with checkpoints, parking decision, proof, and brief report.
- **Key skills:** Demonstrate **Rehearse a standalone timebox** under a timebox; keep the target board and evidence current, park stalled leads with a next action, capture proof, and report only validated results.
- **Command drill:** Set a start time and a bounded standalone-machine checkpoint before beginning the rehearsal.

  ```bash
  date -Is; timedatectl status
  ```

- **IppSec:** [Nibbles — complete retired-machine workflow](https://youtu.be/s_0GcRGv6Ds). Attempt the exercise first; use this retired HTB segment only for post-attempt review.
- **Quiz:** [Day 87: five-question quiz](05-daily-quiz.md#day-87).
### Day 88

**Rehearse an AD transition and report**

- [ ] **Day 88 — Rehearse an AD transition and report** — **3 h**
- **Do:** Run the assigned timed practice task for **Rehearse an AD transition and report**. Start the clock and logger, follow the target board, record each decision, park leads at the checkpoint, capture proof, then debrief and update gaps.
- **Read:** [exam practice](lessons/12-exam-practice.md), [workflow](lessons/01-workflow.md), and [readiness rubric](../labs/capstones/01-readiness-rubric.md).
- **Objective:** Complete one AD transition rehearsal and report every evidence-backed hop.
- **Key skills:** Demonstrate **Rehearse an AD transition and report** under a timebox; keep the target board and evidence current, park stalled leads with a next action, capture proof, and report only validated results.
- **Command drill:** Record each AD transition as an evidence-backed edge with the acting identity.

  ```bash
  printf "Source -> destination -> evidence -> identity -> result\n"
  ```

- **IppSec:** [Forest — BloodHound collection and graph analysis](https://youtu.be/H9FcE_FMZio?t=2660). Attempt the exercise first; use this retired HTB segment only for post-attempt review.
- **Quiz:** [Day 88: five-question quiz](05-daily-quiz.md#day-88).
### Day 89

**Workstation and report rehearsal**

- [ ] **Day 89 — Workstation and report rehearsal** — **3 h**
- **Do:** Run the assigned timed practice task for **Workstation and report rehearsal**. Start the clock and logger, follow the target board, record each decision, park leads at the checkpoint, capture proof, then debrief and update gaps.
- **Read:** [exam practice](lessons/12-exam-practice.md), [workflow](lessons/01-workflow.md), and [readiness rubric](../labs/capstones/01-readiness-rubric.md).
- **Objective:** Verify local clock/tools/report rendering and complete a clean report rehearsal.
- **Key skills:** Demonstrate **Workstation and report rehearsal** under a timebox; keep the target board and evidence current, park stalled leads with a next action, capture proof, and report only validated results.
- **Command drill:** Verify the local report tools and input formats before the final rehearsal.

  ```bash
  pandoc --version; python3 playbook/scripts/validate_report.py --help
  ```

- **IppSec:** [Nibbles — complete retired-machine workflow](https://youtu.be/s_0GcRGv6Ds). Attempt the exercise first; use this retired HTB segment only for post-attempt review.
- **Quiz:** [Day 89: five-question quiz](05-daily-quiz.md#day-89).
### Day 90

**Light review and readiness decision**

- [ ] **Day 90 — Light review and readiness decision** — **3 h**
- **Do:** Run the assigned timed practice task for **Light review and readiness decision**. Start the clock and logger, follow the target board, record each decision, park leads at the checkpoint, capture proof, then debrief and update gaps.
- **Read:** [exam practice](lessons/12-exam-practice.md), [workflow](lessons/01-workflow.md), and [readiness rubric](../labs/capstones/01-readiness-rubric.md).
- **Objective:** Review the private tracker and readiness rubric; choose repeat, extend, or rest from demonstrated evidence.
- **Key skills:** Demonstrate **Light review and readiness decision** under a timebox; keep the target board and evidence current, park stalled leads with a next action, capture proof, and report only validated results.
- **Command drill:** Use the private progress report and readiness rubric to decide whether to repeat or extend study.

  ```bash
  python3 study/scripts/progress.py report
  ```

- **IppSec:** [Nibbles — complete retired-machine workflow](https://youtu.be/s_0GcRGv6Ds). Attempt the exercise first; use this retired HTB segment only for post-attempt review.
- **Quiz:** [Day 90: five-question quiz](05-daily-quiz.md#day-90).

## Progress commands

Run `start DAY` to create a private note with checkboxes for each question’s A–D answer. Tick exactly one answer per question, calculate the score, then choose the status that best reflects the practical work. Use `needs-work` when the skill still requires focused practice.

```bash
python3 study/scripts/progress.py start DAY
python3 study/scripts/progress.py complete DAY --quiz-score 4 --status struggled
python3 study/scripts/progress.py report
```

- `start DAY` creates `work/study-progress/day-NN/session.md` with the local timestamp and reflection prompts. It refuses to overwrite an existing session note.
- `complete DAY --quiz-score SCORE --status STATUS` requires a score (0–5) and status (`solid`, `struggled`, or `needs-work`), checks the day, and stores the result. Add `--minutes N` to override elapsed time.
- `report` writes a private progress summary with completion, streak, time, quiz average, flagged days, next unchecked day, and activity file counts. It reads no note contents.
- The checkbox is a self-report; use practical evidence and the readiness rubric to confirm skill.

## Video and command safety

IppSec videos are walkthroughs of retired Hack The Box machines, not exam predictions, OffSec course material, or permission to copy a technique. Attempt the assigned exercise first and use the linked segment to study reasoning after your attempt. Some videos include techniques or tools that current OffSec rules restrict; follow the current [OSCP Exam Guide](https://help.offsec.com/hc/en-us/articles/360040165632-OSCP-Exam-Guide), not a video. The official [PEN-200 learning plan](https://help.offsec.com/hc/en-us/articles/15541765522196-OffSec-PEN-200-Learning-Plan-12-Week) and current exam control panel remain authoritative.

Navigation: [Study guide](README.md) · [90-day overview](01-study-plan.md) · [daily quizzes](05-daily-quiz.md)
