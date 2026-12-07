# Daily knowledge checks

## Contents

- [How to use the quiz](#how-to-use-the-quiz)
- [Days 1–30](#days-1-30)
- [Days 31–60](#days-31-60)
- [Days 61–90](#days-61-90)
- [Answer key](06-quiz-answers.md)

## How to use the quiz

Run `python3 study/scripts/progress.py start DAY` to create a private session note with answer checkboxes. Answer all five questions without notes first, tick exactly one choice for each question in that private note, and record your score. Do not edit the shared quiz file to store personal answers. Questions progress from command selection through evidence interpretation, next-step judgment, troubleshooting/reporting, and an integrated challenge. Then check the [answer key](06-quiz-answers.md). If you miss it, explain why the correct answer fits the evidence and why the closest distractor fails. Revisit the linked local lesson for every missed or guessed answer before marking that day complete.

These questions test judgment and evidence, not memorized payloads. They are study checks written for this repository; they are not OffSec exam questions.

## Days 1–30

### Day 01

**Calendar:** [Day 01](04-90-day-calendar.md#day-01) · **Answer and examples:** [Day 01 key](06-quiz-answers.md#day-01).

**Question 1 — command selection (starter).** Which command records a sortable local timestamp without starting a scan?

- A. `date -Is`
- B. `nmap -sV "$TARGET"`
- C. `curl "http://$TARGET/"`
- D. `script -c id`

**Question 2 — source quality.** A lab note says “SMB is vulnerable.” Which source most directly supports changing that claim?

- A. A retired-box video title.
- B. A timestamped, scoped scan and a service-specific result tied to this host.
- C. The fact that the target runs Windows.
- D. A list of common SMB CVEs.

**Question 3 — next check.** Port 445 is open and SMB is identified. Which command is a narrow first check for anonymous share listing?

- A. `smbclient -N -L "//$TARGET"`
- B. `nxc smb "$TARGET_SUBNET" -u users.txt -p passwords.txt`
- C. `sqlmap -u "http://$TARGET/"`
- D. `nmap -p- "$TARGET_SUBNET"`

**Question 4 — troubleshooting.** The share-list command is denied. What is the best note and next step?

- A. Mark SMB closed and stop.
- B. Record anonymous listing denied, keep authenticated access untested, and continue with another observed service.
- C. Claim the host has no shares.
- D. Repeat the same anonymous request until it works.

**Question 5 — integrated decision (challenge).**

A scan shows TCP/445 open and an SMB server banner. Which report statement is strongest before further enumeration?

- A. The host is vulnerable to SMB remote code execution.
- B. SMB is exposed on TCP/445; share and authentication behavior remain untested.
- C. The host is a domain controller.
- D. The SMB server permits anonymous access.

### Day 02

**Calendar:** [Day 02](04-90-day-calendar.md#day-02) · **Answer and examples:** [Day 02 key](06-quiz-answers.md#day-02).

**Question 1 — source selection (starter).** Which item defines what may be tested?

- A. The assigned lab/exam scope.
- B. A DNS answer that contains several hosts.
- C. A video showing a large scan.
- D. A route visible from Kali.

**Question 2 — classify evidence.** A certificate contains `portal.lab`. How should you record it?

- A. Confirmed in-scope target.
- B. An observed name and a virtual-host hypothesis to test on an assigned host.
- C. Proof that every `*.lab` host is in scope.
- D. Proof of a web vulnerability.

**Question 3 — command choice.** The lab gave you one hostname and one assigned IP. Which check resolves the hostname using the local configured resolver?

- A. `getent hosts "$DOMAIN"`
- B. `nmap -sn "$DOMAIN/24"`
- C. `hydra -L users.txt -P passwords.txt "$DOMAIN"`
- D. `curl -k -X POST "$DOMAIN"`

**Question 4 — troubleshooting.** The hostname resolves to an unexpected address. What should you do?

- A. Scan both the answer and adjacent addresses.
- B. Preserve the result, compare it with supplied scope/DNS evidence, and do not connect until the assigned target is clear.
- C. Replace the address with a guessed one.
- D. Add the whole range to scope.

**Question 5 — integrated decision (challenge).**

Which record best preserves the difference between fact and hypothesis?

- A. “The server is vulnerable because the banner looks old.”
- B. “Port 80 is open, so the database is probably exposed.”
- C. “The supplied scope lists this host; a certificate names `portal.lab`; virtual hosting is a lead to test.”
- D. “The hostname resolves, so every address in its subnet is in scope.”

### Day 03

**Calendar:** [Day 03](04-90-day-calendar.md#day-03) · **Answer and examples:** [Day 03 key](06-quiz-answers.md#day-03).

**Question 1 — command selection (starter).** Which scan is the calendar's bounded first TCP service-discovery pass for one target?

- A. `nmap -Pn -n --top-ports 1000 --reason -oA "$HOSTDIR/01-recon/scans/top1000" "$TARGET"`
- B. `nmap -p- -A "$TARGET_SUBNET"`
- C. `masscan 0.0.0.0/0 -p1-65535`
- D. `nessus --scan all`

**Question 2 — result interpretation.** A TCP port is `filtered`. What can you conclude?

- A. The service is definitely running.
- B. Probes are being filtered or no response allowed a clearer state; service availability is not confirmed.
- C. The host is down.
- D. The application is vulnerable.

**Question 3 — troubleshooting.** A quick scan finds no ports, but the host is supplied as active. What is a sound next step?

- A. Mark all ports closed.
- B. Check target/scope and scan assumptions, then run a justified fuller scan on that one assigned host.
- C. Expand the scan to its subnet.
- D. Run an exploit against common services.

**Question 4 — evidence.** Why use `-oA` in the example?

- A. It automatically confirms vulnerabilities.
- B. It saves multiple Nmap output formats for later review and reporting.
- C. It hides scan activity.
- D. It performs UDP enumeration.

**Question 5 — integrated decision (challenge).**

Your Nmap scan reports a port as `open|filtered` in a UDP scan. What is the defensible conclusion?

- A. The UDP service is confirmed open.
- B. A firewall is confirmed to be filtering the port.
- C. Nmap received no response that distinguishes an open UDP service from filtering; use a protocol-specific check if justified.
- D. The target is down.

### Day 04

**Calendar:** [Day 04](04-90-day-calendar.md#day-04) · **Answer and examples:** [Day 04 key](06-quiz-answers.md#day-04).

**Question 1 — command selection (starter).** Which option asks Nmap for service/version detection on one already observed port?

- A. `nmap -Pn -n -sV --version-light -p "$PORT" "$TARGET"`
- B. `nmap -sn "$TARGET"`
- C. `nmap --script vuln "$TARGET_SUBNET"`
- D. `nmap -sU -p- "$TARGET_SUBNET"`

**Question 2 — output interpretation.** Nmap labels TCP/8080 `http-proxy`, but a manual request returns an application login page. What is confirmed?

- A. The service must be a forward proxy.
- B. The port responds with HTTP application behavior; the service label needs refinement.
- C. A proxy vulnerability is confirmed.
- D. The application is out of scope.

**Question 3 — next phase.** A version banner conflicts with the page footer. What should you compare?

- A. Only the port number.
- B. Banner, page/source metadata, package/build evidence, and behavior.
- C. The oldest CVE found online.
- D. The result from a different target.

**Question 4 — troubleshooting.** A service-specific client cannot connect although Nmap found the port open. Which order is most useful?

- A. Recheck host/port, protocol, timing/state, then compare with a simple manual connection.
- B. Run the client against every port.
- C. Assume Nmap is wrong and delete its output.
- D. Use an automatic exploit framework.

**Question 5 — integrated decision (challenge).**

Nmap reports HTTP on port 8080, but the browser shows a different application than the banner suggests. What is the best next step?

- A. Trust the service name assigned to port 8080.
- B. Confirm the response and virtual-host context manually, then update the service record.
- C. Run a mass vulnerability scan to resolve the conflict.
- D. Assume the port is a proxy and skip the web application.

### Day 05

**Calendar:** [Day 05](04-90-day-calendar.md#day-05) · **Answer and examples:** [Day 05 key](06-quiz-answers.md#day-05).

**Question 1 — command selection (starter).** Which command asks one confirmed DNS server for a domain SOA record?

- A. `dig @"$DC" "$DOMAIN" SOA +noall +answer`
- B. `nmap -p- "$DOMAIN/24"`
- C. `smbclient -L "//$DOMAIN"`
- D. `curl -X AXFR "$DOMAIN"`

**Question 2 — result interpretation.** A DNS server returns `NOERROR` with no answer records for a query. What does that establish?

- A. The queried record was not returned in that response; it does not prove the domain has no records.
- B. The server is vulnerable.
- C. The domain does not exist.
- D. A zone transfer succeeded.

**Question 3 — troubleshooting.** An AXFR request is refused. What is a proportionate next DNS check?

- A. Query a specific record type supported by the lab evidence, such as SOA or A.
- B. Guess thousands of hostnames at maximum rate.
- C. Spray DNS with arbitrary labels.
- D. Claim the DNS service is closed.

**Question 4 — reporting.** What context should accompany a DNS result?

- A. Resolver, queried name/type, timestamp, response, and whether the result was authoritative or cached when known.
- B. Only “DNS works.”
- C. A guessed list of internal hosts.
- D. The Kali interface MAC address.

**Question 5 — integrated decision (challenge).**

An `AXFR` request returns `REFUSED`. Which statement is correct?

- A. The DNS server has no records for the domain.
- B. Zone transfer was denied for this query; other DNS records may still be available.
- C. The domain does not exist.
- D. The DNS server is vulnerable because it answered.

### Day 06

**Calendar:** [Day 06](04-90-day-calendar.md#day-06) · **Answer and examples:** [Day 06 key](06-quiz-answers.md#day-06).

**Question 1 — command selection (starter).** Which command requests an anonymous SMB share list without a password?

- A. `smbclient -N -L "//$TARGET"`
- B. `smbclient "//$TARGET" -U administrator%password`
- C. `nxc smb "$TARGET_SUBNET" -u users.txt -p passwords.txt`
- D. `rpcclient -U administrator "$TARGET"`

**Question 2 — result interpretation.** `smbclient -N -L` is denied. What is the narrow result?

- A. Anonymous share listing was denied for this request.
- B. No shares exist.
- C. SMB is absent.
- D. The machine is a domain controller.

**Question 3 — next check.** Anonymous SMB is denied, but RPC is observed. Which next query can answer a narrow domain-information question?

- A. `rpcclient -N -U '' "$TARGET" -c 'querydominfo'`
- B. `nmap -p- "$TARGET_SUBNET"`
- C. `john --wordlist=users.txt "$TARGET"`
- D. `curl "http://$TARGET/"`

**Question 4 — credential handling.** A username appears in RPC output. What should you do with it?

- A. Treat it as a valid password.
- B. Record its source; use it only in an evidence-backed lab check and do not place it in a password list by default.
- C. Spray it across every host.
- D. Publish it in the report.

**Question 5 — integrated decision (challenge).**

An anonymous SMB share listing returns `NT_STATUS_ACCESS_DENIED`. What should you record?

- A. Anonymous access is denied for that operation; authenticated share behavior is still unknown.
- B. SMB is not running.
- C. The host has no shares.
- D. A valid username was discovered.

### Day 07

**Calendar:** [Day 07](04-90-day-calendar.md#day-07) · **Answer and examples:** [Day 07 key](06-quiz-answers.md#day-07).

**Question 1 — command selection (starter).** Which command helps show when local evidence files were modified without displaying their contents?

- A. `find "$HOSTDIR/01-recon" -type f -printf '%TY-%Tm-%TdT%TH:%TM %p\n'`
- B. `cat "$HOSTDIR"/**`
- C. `strings /etc/shadow`
- D. `nmap -sV "$HOSTDIR"`

**Question 2 — evidence interpretation.** A screenshot shows terminal output but omits the target and command. What is its limitation?

- A. It may not establish which target or test produced the output.
- B. It proves the command was successful.
- C. It replaces raw scan output.
- D. It confirms a vulnerability.

**Question 3 — report structure.** Which sequence best supports reproducibility?

- A. Claim → guess → screenshot.
- B. Scope/target → observation → command and relevant output → interpretation → next step.
- C. Exploit name → result.
- D. All commands in one unlabelled transcript.

**Question 4 — handling an untested lead.** What should the note say?

- A. “Confirmed” to avoid losing the lead.
- B. Why it was not tested, what evidence would justify it, and the next action or park condition.
- C. Nothing; untested work is irrelevant.
- D. A made-up successful result.

**Question 5 — integrated decision (challenge).**

Which item is the best evidence for a report claim that a service was reachable during testing?

- A. A note written from memory after the lab.
- B. A screenshot of the desktop with no target context.
- C. Timestamped scan output showing the target, port, state, command, and result.
- D. A link to a walkthrough of a similar machine.

### Day 08

**Calendar:** [Day 08](04-90-day-calendar.md#day-08) · **Answer and examples:** [Day 08 key](06-quiz-answers.md#day-08).

**Question 1 — command selection (starter).** Which command captures an HTTP response with headers for a baseline?

- A. `curl -i "http://$TARGET/"`
- B. `john --show "$TARGET"`
- C. `rpcclient "$TARGET"`
- D. `nmap --script vuln "$TARGET_SUBNET"`

**Question 2 — result interpretation.** `/admin` and a random nonexistent path return the same page and length. What is likely?

- A. A soft-404 or generic response; `/admin` is not yet confirmed as real content.
- B. An admin portal is confirmed.
- C. Authentication is bypassed.
- D. SQL injection is confirmed.

**Question 3 — next phase.** A page links to `/api/v1/status`. What is the most useful next step?

- A. Inspect that observed route and its normal methods/responses, keeping the request scoped.
- B. Guess every API endpoint.
- C. Run SQLmap immediately.
- D. Try a password list.

**Question 4 — troubleshooting.** The browser and `curl` show different pages. What should you compare?

- A. Host header, cookies/session, redirects, user agent, and request method.
- B. Only the page title.
- C. The target subnet size.
- D. A random upload.

**Question 5 — integrated decision (challenge).**

You receive HTTP 200 for `/admin` and `/random-nonexistent`. What should you do before treating `/admin` as real content?

- A. Assume both are valid pages.
- B. Compare body, redirect, length, and application behavior with a known nonexistent-path baseline.
- C. Try default passwords on `/admin`.
- D. Run SQLmap against both paths.

### Day 09

**Calendar:** [Day 09](04-90-day-calendar.md#day-09) · **Answer and examples:** [Day 09 key](06-quiz-answers.md#day-09).

**Question 1 — tool workflow (starter).** In Burp, where should a captured request go for a controlled manual edit?

- A. Repeater.
- B. Intruder with a large password list.
- C. Scanner automation.
- D. Project settings.

**Question 2 — state handling.** A form uses a CSRF token and session cookie. Which baseline is valid?

- A. A fresh captured request with current token/cookie state.
- B. A request copied from another account.
- C. A stale token from yesterday.
- D. A manually guessed cookie.

**Question 3 — experiment design.** To test whether one form field changes the result, what should stay constant?

- A. Session, token, method, path, and other fields; change only the field under test.
- B. Change every field at once.
- C. Send requests from multiple accounts simultaneously.
- D. Clear all cookies after every request.

**Question 4 — evidence handling.** A Burp history contains cookies and credentials. Where should it be stored?

- A. In a private, Git-ignored host folder with sensitive values protected.
- B. In the public repository.
- C. In the report screenshot unredacted.
- D. In a shared online paste.

**Question 5 — integrated decision (challenge).**

In Burp Repeater, changing a parameter also changes a CSRF token and session cookie. What is the best test method?

- A. Reuse the stale token to isolate the parameter.
- B. Capture a fresh valid request, change one field, and preserve the session/token context.
- C. Disable CSRF protection in the browser.
- D. Send the request repeatedly until the result changes.

### Day 10

**Calendar:** [Day 10](04-90-day-calendar.md#day-10) · **Answer and examples:** [Day 10 key](06-quiz-answers.md#day-10).

**Question 1 — command selection (starter).** Which setting makes the daily content-discovery example more proportionate?

- A. A small relevant list and a low request rate against one observed host.
- B. Every list with maximum threads against a subnet.
- C. A password list against all forms.
- D. A full vulnerability scan.

**Question 2 — output interpretation.** A tool reports a path with status 200, but the body matches the baseline not-found page. What is the right status?

- A. Candidate path; false positive likely, verify manually.
- B. Vulnerability confirmed.
- C. File upload confirmed.
- D. Access control bypass confirmed.

**Question 3 — troubleshoot.** Content discovery returns thousands of identical results. What should you do?

- A. Compare the soft-404 response and adjust a justified filter or stop the noisy run.
- B. Increase thread count.
- C. Treat every result as valid.
- D. Try login credentials against every path.

**Question 4 — next phase.** A discovered API path returns JSON. What should you inspect next?

- A. The observed methods, fields, auth state, and response behavior using one controlled request.
- B. Every possible HTTP method automatically.
- C. The entire backing database.
- D. Adjacent hosts.

**Question 5 — integrated decision (challenge).**

A content-discovery tool finds `/backup`. The response is 200 but contains the standard not-found page. What is the correct interpretation?

- A. A backup file was found.
- B. The path is a confirmed vulnerability.
- C. The status code alone is insufficient; compare the response with a nonexistent-path baseline.
- D. The server is vulnerable to directory traversal.

### Day 11

**Calendar:** [Day 11](04-90-day-calendar.md#day-11) · **Answer and examples:** [Day 11 key](06-quiz-answers.md#day-11).

**Question 1 — command selection (starter).** How should you encode a path parameter for a controlled test?

- A. `curl -G --data-urlencode 'file=VALUE' "$URL/view"`
- B. Paste arbitrary bytes into every input.
- C. Use a password-spraying tool.
- D. Change the HTTP host to a guessed subnet address.

**Question 2 — result interpretation.** The server returns a file still inside the intended directory. What does that prove?

- A. The exact outside-directory access is not demonstrated.
- B. Traversal is confirmed.
- C. Arbitrary file read is confirmed.
- D. Authentication is bypassed.

**Question 3 — troubleshooting.** One encoding form is blocked. What is a sound experiment?

- A. Change one encoding/normalization layer at a time and compare to baseline.
- B. Send hundreds of variants at once.
- C. Assume a WAF and stop documenting.
- D. Upload an executable.

**Question 4 — report evidence.** What minimum comparison supports a traversal claim?

- A. Baseline request and a controlled request showing a repeatable file outside the allowed path.
- B. A request containing `../` only.
- C. A 200 status by itself.
- D. A similar retired-machine solution.

**Question 5 — integrated decision (challenge).**

A path parameter accepts `%2e%2e%2f` but the response still returns a file inside the intended directory. What conclusion fits best?

- A. Traversal is confirmed because the encoded string was accepted.
- B. The input was accepted, but access outside the intended directory has not been demonstrated.
- C. URL encoding bypassed authentication.
- D. The file system is case-sensitive.

### Day 12

**Calendar:** [Day 12](04-90-day-calendar.md#day-12) · **Answer and examples:** [Day 12 key](06-quiz-answers.md#day-12).

**Question 1 — concept check (starter).** Which result is file disclosure rather than proof of server-side inclusion?

- A. The response displays raw file text.
- B. The server evaluates a harmless lab-only included test file in application context.
- C. The page uses a `page` parameter.
- D. The server returns HTTP 200.

**Question 2 — command selection.** Which check is appropriate when an observed `page` parameter may read a lab file?

- A. A single URL-encoded request for a benign known file in the authorized lab.
- B. A recursive filesystem download.
- C. A SQL password spray.
- D. A scan of every host.

**Question 3 — troubleshooting.** A wrapper string appears in the URL but the server returns it literally. What remains unproven?

- A. Server-side interpretation or code execution.
- B. That the parameter exists.
- C. That HTTP works.
- D. That the request reached the server.

**Question 4 — reporting.** What phrase is most accurate when raw content is returned but no evaluation occurs?

- A. “File disclosure observed; server-side interpretation not demonstrated.”
- B. “Remote code execution confirmed.”
- C. “Root access achieved.”
- D. “All files are readable.”

**Question 5 — integrated decision (challenge).**

Which observation best distinguishes file inclusion from simple file disclosure?

- A. A path is reflected in the response.
- B. A file's raw text is returned.
- C. The server interprets included content in the application context, demonstrated by a controlled lab result.
- D. The request contains `page=`.

### Day 13

**Calendar:** [Day 13](04-90-day-calendar.md#day-13) · **Answer and examples:** [Day 13 key](06-quiz-answers.md#day-13).

**Question 1 — command/evidence (starter).** Before changing an upload request, what should you capture?

- A. The original multipart request and an ordinary harmless baseline file.
- B. Only the browser URL.
- C. A generated reverse shell.
- D. Every possible extension at once.

**Question 2 — interpret result.** A text marker is accepted with a changed MIME type but unchanged contents. What is shown?

- A. The endpoint's behavior changed with the declared MIME type; execution is not proven.
- B. Arbitrary code execution.
- C. The file is executable.
- D. The upload directory is public.

**Question 3 — troubleshooting.** Upload fails after you changed extension, MIME type, and content together. What next?

- A. Return to baseline and change one property at a time.
- B. Change all values again.
- C. Add a shell payload.
- D. Call the endpoint repeatedly.

**Question 4 — reporting.** A file can be downloaded from a returned path. What is the next distinction to test?

- A. Whether it is merely stored/served or interpreted by the server, using a harmless lab marker.
- B. Whether it can compromise other users.
- C. Whether the host has SMB.
- D. Whether the file is in Git.

**Question 5 — integrated decision (challenge).**

A harmless `.txt` file uploads successfully and can be downloaded. What has been proven?

- A. The server executes uploaded files.
- B. The upload endpoint accepted and stored/retrieved that file; execution is not proven.
- C. The server trusts MIME type.
- D. The upload directory is writable by all users.

### Day 14

**Calendar:** [Day 14](04-90-day-calendar.md#day-14) · **Answer and examples:** [Day 14 key](06-quiz-answers.md#day-14).

**Question 1 — safe test input (starter).** Which marker is appropriate for a purpose-built command-injection lab?

- A. A harmless fixed string such as `LAB_MARKER` appended to a controlled identity check.
- B. A persistence command.
- C. A destructive filesystem command.
- D. A payload aimed at another host.

**Question 2 — source distinction.** The browser displays an error after a separator, but the server response contains no marker. What is proven?

- A. Command execution is not yet confirmed.
- B. Remote shell access is confirmed.
- C. Every form field is injectable.
- D. The target is Linux.

**Question 3 — troubleshooting.** A harmless marker appears only when the field contains a separator. What should you check?

- A. Repeat the paired baseline/control in the same session and confirm server-side origin.
- B. Send a reverse shell.
- C. Increase request rate.
- D. Assume all OS command syntax works.

**Question 4 — next step.** Once minimal command execution is confirmed in the lab, what is the report focus?

- A. Exact field/request, baseline, controlled input, output, impact, and remediation.
- B. Every payload you can think of.
- C. A claim that the whole host is compromised.
- D. Only the target's IP.

**Question 5 — integrated decision (challenge).**

A diagnostic form returns the text `LAB_MARKER` after a harmless command separator test. What additional check most directly strengthens the finding?

- A. Repeat the same request 100 times.
- B. Compare a baseline and a controlled request, confirming the marker is produced server-side and the field reaches the command path.
- C. Upload a reverse shell.
- D. Assume every parameter is injectable.

### Day 15

**Calendar:** [Day 15](04-90-day-calendar.md#day-15) · **Answer and examples:** [Day 15 key](06-quiz-answers.md#day-15).

**Question 1 — command selection (starter).** Which change best isolates a numeric SQL condition in a lab request?

- A. Change only the observed `id` parameter and preserve the rest of the baseline request.
- B. Change path, method, cookie, and every parameter together.
- C. Run an automatic SQL exploit tool.
- D. Switch to a different target.

**Question 2 — result interpretation.** A single quote produces an HTTP 500. What does that prove?

- A. Only that the request produced an error; SQL injection needs repeatable, explained evidence.
- B. Database access.
- C. UNION injection.
- D. Command execution.

**Question 3 — practical test.** Which pair is strongest for a numeric Boolean hypothesis?

- A. Matched true and false predicates under otherwise identical requests.
- B. Two unrelated malformed inputs.
- C. One quote and one path scan.
- D. A screenshot of the login page.

**Question 4 — troubleshooting.** True and false requests now return the same result because the session expired. What should you do?

- A. Re-establish a valid baseline/session, then repeat the pair.
- B. Declare the injection false.
- C. Switch to SQLmap.
- D. Dump the database.

**Question 5 — integrated decision (challenge).**

Which SQLi test pair gives the strongest initial evidence for a numeric Boolean condition?

- A. Two unrelated malformed strings with different responses.
- B. Matched true and false conditions with all other request state held constant.
- C. A single HTTP 500 response.
- D. A directory scan and a SQL query.

### Day 16

**Calendar:** [Day 16](04-90-day-calendar.md#day-16) · **Answer and examples:** [Day 16 key](06-quiz-answers.md#day-16).

**Question 1 — command choice (starter).** For **Error-based SQL injection**, which is the best first, bounded action in the assigned practice lab?

- A. `curl -i "$URL/item?id=1%27"`
- B. Run an automated exploit against every discovered host.
- C. Expand the command to the entire adjacent subnet.
- D. Skip recording scope and output until a result appears.

**Question 2 — evidence interpretation.** During **Error-based SQL injection**, a tool returns a result consistent with the current hypothesis, but it has not been independently confirmed. What should you record?

- A. The vulnerability is confirmed because the tool reported it.
- B. The exact command, target, timestamp, relevant output, and a provisional interpretation; mark the claim unconfirmed.
- C. Only the most interesting line, without the command or target.
- D. A stronger impact claim so the report reads clearly.

**Question 3 — practical next step.** Your first check for **Error-based SQL injection** gives an ambiguous or negative result. Which response best advances the assessment?

- A. Repeat the same command unchanged until it succeeds.
- B. Try the same lead against unrelated hosts.
- C. Check the assumptions and inputs, make one evidence-led adjustment, record the result, then move to another observed lead if uncertainty remains.
- D. Mark the attack path impossible without noting what was tested.

**Question 4 — troubleshooting and reporting.** While practicing **Error-based SQL injection**, a check fails or produces no useful result. What is the strongest note?

- A. “Failed.”
- B. “Not vulnerable.”
- C. “The tool is broken.”
- D. Record scope, time, command or request, relevant output, what the result does and does not establish, status (`Tried / no result` or `Untested`), and the next distinct action.

**Question 5 — integrated decision (challenge).**

A quote produces a database-looking error once, but the same request later returns a generic page. What is the best conclusion?

- A. SQL injection is confirmed.
- B. The first error proves data extraction is possible.
- C. The result is not yet repeatable; preserve both responses and investigate state, input handling, and baseline.
- D. Start automated SQL exploitation.

### Day 17

**Calendar:** [Day 17](04-90-day-calendar.md#day-17) · **Answer and examples:** [Day 17 key](06-quiz-answers.md#day-17).

**Question 1 — command choice (starter).** For **UNION reasoning**, which is the best first, bounded action in the assigned practice lab?

- A. `curl -i "$URL/item?id=1 UNION SELECT NULL,NULL-- -"`
- B. Run an automated exploit against every discovered host.
- C. Expand the command to the entire adjacent subnet.
- D. Skip recording scope and output until a result appears.

**Question 2 — evidence interpretation.** During **UNION reasoning**, a tool returns a result consistent with the current hypothesis, but it has not been independently confirmed. What should you record?

- A. The vulnerability is confirmed because the tool reported it.
- B. The exact command, target, timestamp, relevant output, and a provisional interpretation; mark the claim unconfirmed.
- C. Only the most interesting line, without the command or target.
- D. A stronger impact claim so the report reads clearly.

**Question 3 — practical next step.** Your first check for **UNION reasoning** gives an ambiguous or negative result. Which response best advances the assessment?

- A. Repeat the same command unchanged until it succeeds.
- B. Try the same lead against unrelated hosts.
- C. Check the assumptions and inputs, make one evidence-led adjustment, record the result, then move to another observed lead if uncertainty remains.
- D. Mark the attack path impossible without noting what was tested.

**Question 4 — troubleshooting and reporting.** While practicing **UNION reasoning**, a check fails or produces no useful result. What is the strongest note?

- A. “Failed.”
- B. “Not vulnerable.”
- C. “The tool is broken.”
- D. Record scope, time, command or request, relevant output, what the result does and does not establish, status (`Tried / no result` or `Untested`), and the next distinct action.

**Question 5 — integrated decision (challenge).**

A `UNION SELECT NULL,NULL` produces a result in a lab. What does that establish by itself?

- A. The database has exactly two columns.
- B. The query accepted a two-expression union under that request; column alignment and impact still need interpretation.
- C. The database is PostgreSQL.
- D. Arbitrary command execution is possible.

### Day 18

**Calendar:** [Day 18](04-90-day-calendar.md#day-18) · **Answer and examples:** [Day 18 key](06-quiz-answers.md#day-18).

**Question 1 — command choice (starter).** For **Blind SQL injection**, which is the best first, bounded action in the assigned practice lab?

- A. `curl -i "$URL/item?id=1 AND 1=1"`
- B. Run an automated exploit against every discovered host.
- C. Expand the command to the entire adjacent subnet.
- D. Skip recording scope and output until a result appears.

**Question 2 — evidence interpretation.** During **Blind SQL injection**, a tool returns a result consistent with the current hypothesis, but it has not been independently confirmed. What should you record?

- A. The vulnerability is confirmed because the tool reported it.
- B. The exact command, target, timestamp, relevant output, and a provisional interpretation; mark the claim unconfirmed.
- C. Only the most interesting line, without the command or target.
- D. A stronger impact claim so the report reads clearly.

**Question 3 — practical next step.** Your first check for **Blind SQL injection** gives an ambiguous or negative result. Which response best advances the assessment?

- A. Repeat the same command unchanged until it succeeds.
- B. Try the same lead against unrelated hosts.
- C. Check the assumptions and inputs, make one evidence-led adjustment, record the result, then move to another observed lead if uncertainty remains.
- D. Mark the attack path impossible without noting what was tested.

**Question 4 — troubleshooting and reporting.** While practicing **Blind SQL injection**, a check fails or produces no useful result. What is the strongest note?

- A. “Failed.”
- B. “Not vulnerable.”
- C. “The tool is broken.”
- D. Record scope, time, command or request, relevant output, what the result does and does not establish, status (`Tried / no result` or `Untested`), and the next distinct action.

**Question 5 — integrated decision (challenge).**

For a blind SQLi hypothesis, the true and false conditions return different byte counts once. What should you do next?

- A. Treat the difference as conclusive.
- B. Repeat a control and paired conditions while keeping session and request state stable.
- C. Dump the database to see if the issue is real.
- D. Switch immediately to SQLmap.

### Day 19

**Calendar:** [Day 19](04-90-day-calendar.md#day-19) · **Answer and examples:** [Day 19 key](06-quiz-answers.md#day-19).

**Question 1 — command choice (starter).** For **Client-side reconnaissance**, which is the best first, bounded action in the assigned practice lab?

- A. `curl -i "$URL/"`
- B. Run an automated exploit against every discovered host.
- C. Expand the command to the entire adjacent subnet.
- D. Skip recording scope and output until a result appears.

**Question 2 — evidence interpretation.** During **Client-side reconnaissance**, a tool returns a result consistent with the current hypothesis, but it has not been independently confirmed. What should you record?

- A. The vulnerability is confirmed because the tool reported it.
- B. The exact command, target, timestamp, relevant output, and a provisional interpretation; mark the claim unconfirmed.
- C. Only the most interesting line, without the command or target.
- D. A stronger impact claim so the report reads clearly.

**Question 3 — practical next step.** Your first check for **Client-side reconnaissance** gives an ambiguous or negative result. Which response best advances the assessment?

- A. Repeat the same command unchanged until it succeeds.
- B. Try the same lead against unrelated hosts.
- C. Check the assumptions and inputs, make one evidence-led adjustment, record the result, then move to another observed lead if uncertainty remains.
- D. Mark the attack path impossible without noting what was tested.

**Question 4 — troubleshooting and reporting.** While practicing **Client-side reconnaissance**, a check fails or produces no useful result. What is the strongest note?

- A. “Failed.”
- B. “Not vulnerable.”
- C. “The tool is broken.”
- D. Record scope, time, command or request, relevant output, what the result does and does not establish, status (`Tried / no result` or `Untested`), and the next distinct action.

**Question 5 — integrated decision (challenge).**

A page uses JavaScript to render a value, but editing the request shows the server response never contains that value. Which next check is most relevant?

- A. Inspect the client-side source and DOM sink, then test only in the authorized browser/lab.
- B. Conclude the server has SQL injection.
- C. Try the value on every form in the site.
- D. Disable browser security.

### Day 20

**Calendar:** [Day 20](04-90-day-calendar.md#day-20) · **Answer and examples:** [Day 20 key](06-quiz-answers.md#day-20).

**Question 1 — command choice (starter).** For **XSS evidence and boundaries**, which is the best first, bounded action in the assigned practice lab?

- A. `curl -i "$URL/search?q=LAB_MARKER"`
- B. Run an automated exploit against every discovered host.
- C. Expand the command to the entire adjacent subnet.
- D. Skip recording scope and output until a result appears.

**Question 2 — evidence interpretation.** During **XSS evidence and boundaries**, a tool returns a result consistent with the current hypothesis, but it has not been independently confirmed. What should you record?

- A. The vulnerability is confirmed because the tool reported it.
- B. The exact command, target, timestamp, relevant output, and a provisional interpretation; mark the claim unconfirmed.
- C. Only the most interesting line, without the command or target.
- D. A stronger impact claim so the report reads clearly.

**Question 3 — practical next step.** Your first check for **XSS evidence and boundaries** gives an ambiguous or negative result. Which response best advances the assessment?

- A. Repeat the same command unchanged until it succeeds.
- B. Try the same lead against unrelated hosts.
- C. Check the assumptions and inputs, make one evidence-led adjustment, record the result, then move to another observed lead if uncertainty remains.
- D. Mark the attack path impossible without noting what was tested.

**Question 4 — troubleshooting and reporting.** While practicing **XSS evidence and boundaries**, a check fails or produces no useful result. What is the strongest note?

- A. “Failed.”
- B. “Not vulnerable.”
- C. “The tool is broken.”
- D. Record scope, time, command or request, relevant output, what the result does and does not establish, status (`Tried / no result` or `Untested`), and the next distinct action.

**Question 5 — integrated decision (challenge).**

A stored XSS test displays harmless text in your own test account but not in another user's page. What can you report?

- A. A stored XSS affecting all users.
- B. A reflected XSS.
- C. The current evidence shows stored content in one tested context; affected role, sink, and execution impact need more validation.
- D. Account takeover is confirmed.

### Day 21

**Calendar:** [Day 21](04-90-day-calendar.md#day-21) · **Answer and examples:** [Day 21 key](06-quiz-answers.md#day-21).

**Question 1 — command choice (starter).** For **Review SQLi and client-side findings**, which is the best first, bounded action in the assigned practice lab?

- A. `curl -i "$URL/"`
- B. Run an automated exploit against every discovered host.
- C. Expand the command to the entire adjacent subnet.
- D. Skip recording scope and output until a result appears.

**Question 2 — evidence interpretation.** During **Review SQLi and client-side findings**, a tool returns a result consistent with the current hypothesis, but it has not been independently confirmed. What should you record?

- A. The vulnerability is confirmed because the tool reported it.
- B. The exact command, target, timestamp, relevant output, and a provisional interpretation; mark the claim unconfirmed.
- C. Only the most interesting line, without the command or target.
- D. A stronger impact claim so the report reads clearly.

**Question 3 — practical next step.** Your first check for **Review SQLi and client-side findings** gives an ambiguous or negative result. Which response best advances the assessment?

- A. Repeat the same command unchanged until it succeeds.
- B. Try the same lead against unrelated hosts.
- C. Check the assumptions and inputs, make one evidence-led adjustment, record the result, then move to another observed lead if uncertainty remains.
- D. Mark the attack path impossible without noting what was tested.

**Question 4 — troubleshooting and reporting.** While practicing **Review SQLi and client-side findings**, a check fails or produces no useful result. What is the strongest note?

- A. “Failed.”
- B. “Not vulnerable.”
- C. “The tool is broken.”
- D. Record scope, time, command or request, relevant output, what the result does and does not establish, status (`Tried / no result` or `Untested`), and the next distinct action.

**Question 5 — integrated decision (challenge).**

Which report finding is most reproducible?

- A. “SQLi found; see screenshot.”
- B. “The page seems unsafe.”
- C. Exact route, method, parameter, baseline, paired inputs, repeatable response difference, impact, and evidence references.
- D. A list of every payload considered.

### Day 22

**Calendar:** [Day 22](04-90-day-calendar.md#day-22) · **Answer and examples:** [Day 22 key](06-quiz-answers.md#day-22).

**Question 1 — command choice (starter).** For **Identify the exact product and version**, which is the best first, bounded action in the assigned practice lab?

- A. `searchsploit "PRODUCT VERSION"`
- B. Run an automated exploit against every discovered host.
- C. Expand the command to the entire adjacent subnet.
- D. Skip recording scope and output until a result appears.

**Question 2 — evidence interpretation.** During **Identify the exact product and version**, a tool returns a result consistent with the current hypothesis, but it has not been independently confirmed. What should you record?

- A. The vulnerability is confirmed because the tool reported it.
- B. The exact command, target, timestamp, relevant output, and a provisional interpretation; mark the claim unconfirmed.
- C. Only the most interesting line, without the command or target.
- D. A stronger impact claim so the report reads clearly.

**Question 3 — practical next step.** Your first check for **Identify the exact product and version** gives an ambiguous or negative result. Which response best advances the assessment?

- A. Repeat the same command unchanged until it succeeds.
- B. Try the same lead against unrelated hosts.
- C. Check the assumptions and inputs, make one evidence-led adjustment, record the result, then move to another observed lead if uncertainty remains.
- D. Mark the attack path impossible without noting what was tested.

**Question 4 — troubleshooting and reporting.** While practicing **Identify the exact product and version**, a check fails or produces no useful result. What is the strongest note?

- A. “Failed.”
- B. “Not vulnerable.”
- C. “The tool is broken.”
- D. Record scope, time, command or request, relevant output, what the result does and does not establish, status (`Tried / no result` or `Untested`), and the next distinct action.

**Question 5 — integrated decision (challenge).**

A banner says `Product 2.4`, while package metadata suggests a patched vendor build. What is the best exploit-research decision?

- A. Assume the upstream version is vulnerable.
- B. Confirm the package/build and backport status before matching an advisory.
- C. Run every exploit with a similar title.
- D. Ignore the conflicting evidence.

### Day 23

**Calendar:** [Day 23](04-90-day-calendar.md#day-23) · **Answer and examples:** [Day 23 key](06-quiz-answers.md#day-23).

**Question 1 — command choice (starter).** For **Search and source provenance**, which is the best first, bounded action in the assigned practice lab?

- A. `git log --oneline --all`
- B. Run an automated exploit against every discovered host.
- C. Expand the command to the entire adjacent subnet.
- D. Skip recording scope and output until a result appears.

**Question 2 — evidence interpretation.** During **Search and source provenance**, a tool returns a result consistent with the current hypothesis, but it has not been independently confirmed. What should you record?

- A. The vulnerability is confirmed because the tool reported it.
- B. The exact command, target, timestamp, relevant output, and a provisional interpretation; mark the claim unconfirmed.
- C. Only the most interesting line, without the command or target.
- D. A stronger impact claim so the report reads clearly.

**Question 3 — practical next step.** Your first check for **Search and source provenance** gives an ambiguous or negative result. Which response best advances the assessment?

- A. Repeat the same command unchanged until it succeeds.
- B. Try the same lead against unrelated hosts.
- C. Check the assumptions and inputs, make one evidence-led adjustment, record the result, then move to another observed lead if uncertainty remains.
- D. Mark the attack path impossible without noting what was tested.

**Question 4 — troubleshooting and reporting.** While practicing **Search and source provenance**, a check fails or produces no useful result. What is the strongest note?

- A. “Failed.”
- B. “Not vulnerable.”
- C. “The tool is broken.”
- D. Record scope, time, command or request, relevant output, what the result does and does not establish, status (`Tried / no result` or `Untested`), and the next distinct action.

**Question 5 — integrated decision (challenge).**

SearchSploit returns an exploit for the exact product name but not the observed version. What should you verify?

- A. Whether the title contains the product name.
- B. Affected version range, configuration, source provenance, and preconditions against the target evidence.
- C. Whether the exploit has many downloads.
- D. Whether the exploit works on a different machine.

### Day 24

**Calendar:** [Day 24](04-90-day-calendar.md#day-24) · **Answer and examples:** [Day 24 key](06-quiz-answers.md#day-24).

**Question 1 — command choice (starter).** For **Read a proof of concept before running it**, which is the best first, bounded action in the assigned practice lab?

- A. `sed -n "1,220p" poc.py`
- B. Run an automated exploit against every discovered host.
- C. Expand the command to the entire adjacent subnet.
- D. Skip recording scope and output until a result appears.

**Question 2 — evidence interpretation.** During **Read a proof of concept before running it**, a tool returns a result consistent with the current hypothesis, but it has not been independently confirmed. What should you record?

- A. The vulnerability is confirmed because the tool reported it.
- B. The exact command, target, timestamp, relevant output, and a provisional interpretation; mark the claim unconfirmed.
- C. Only the most interesting line, without the command or target.
- D. A stronger impact claim so the report reads clearly.

**Question 3 — practical next step.** Your first check for **Read a proof of concept before running it** gives an ambiguous or negative result. Which response best advances the assessment?

- A. Repeat the same command unchanged until it succeeds.
- B. Try the same lead against unrelated hosts.
- C. Check the assumptions and inputs, make one evidence-led adjustment, record the result, then move to another observed lead if uncertainty remains.
- D. Mark the attack path impossible without noting what was tested.

**Question 4 — troubleshooting and reporting.** While practicing **Read a proof of concept before running it**, a check fails or produces no useful result. What is the strongest note?

- A. “Failed.”
- B. “Not vulnerable.”
- C. “The tool is broken.”
- D. Record scope, time, command or request, relevant output, what the result does and does not establish, status (`Tried / no result` or `Untested`), and the next distinct action.

**Question 5 — integrated decision (challenge).**

Which code feature is the strongest reason to pause before running a proof of concept?

- A. It prints a version string.
- B. It contains a hard-coded callback address and deletes files outside the lab directory.
- C. It imports a standard library.
- D. It has comments.

### Day 25

**Calendar:** [Day 25](04-90-day-calendar.md#day-25) · **Answer and examples:** [Day 25 key](06-quiz-answers.md#day-25).

**Question 1 — command choice (starter).** For **Adapt and validate a lab exploit**, which is the best first, bounded action in the assigned practice lab?

- A. `git diff -- poc.py`
- B. Run an automated exploit against every discovered host.
- C. Expand the command to the entire adjacent subnet.
- D. Skip recording scope and output until a result appears.

**Question 2 — evidence interpretation.** During **Adapt and validate a lab exploit**, a tool returns a result consistent with the current hypothesis, but it has not been independently confirmed. What should you record?

- A. The vulnerability is confirmed because the tool reported it.
- B. The exact command, target, timestamp, relevant output, and a provisional interpretation; mark the claim unconfirmed.
- C. Only the most interesting line, without the command or target.
- D. A stronger impact claim so the report reads clearly.

**Question 3 — practical next step.** Your first check for **Adapt and validate a lab exploit** gives an ambiguous or negative result. Which response best advances the assessment?

- A. Repeat the same command unchanged until it succeeds.
- B. Try the same lead against unrelated hosts.
- C. Check the assumptions and inputs, make one evidence-led adjustment, record the result, then move to another observed lead if uncertainty remains.
- D. Mark the attack path impossible without noting what was tested.

**Question 4 — troubleshooting and reporting.** While practicing **Adapt and validate a lab exploit**, a check fails or produces no useful result. What is the strongest note?

- A. “Failed.”
- B. “Not vulnerable.”
- C. “The tool is broken.”
- D. Record scope, time, command or request, relevant output, what the result does and does not establish, status (`Tried / no result` or `Untested`), and the next distinct action.

**Question 5 — integrated decision (challenge).**

An exploit requires changing a target address and a request path. What is the best source-handling practice?

- A. Edit the original file and keep no record.
- B. Save an original copy, make the minimum edits, diff them, record why, then test only in the lab.
- C. Rewrite it from memory.
- D. Suppress all errors and retry.

### Day 26

**Calendar:** [Day 26](04-90-day-calendar.md#day-26) · **Answer and examples:** [Day 26 key](06-quiz-answers.md#day-26).

**Question 1 — command choice (starter).** For **Compile and troubleshoot assigned exploit code**, which is the best first, bounded action in the assigned practice lab?

- A. `file exploit.c && gcc -Wall -Wextra -o exploit exploit.c`
- B. Run an automated exploit against every discovered host.
- C. Expand the command to the entire adjacent subnet.
- D. Skip recording scope and output until a result appears.

**Question 2 — evidence interpretation.** During **Compile and troubleshoot assigned exploit code**, a tool returns a result consistent with the current hypothesis, but it has not been independently confirmed. What should you record?

- A. The vulnerability is confirmed because the tool reported it.
- B. The exact command, target, timestamp, relevant output, and a provisional interpretation; mark the claim unconfirmed.
- C. Only the most interesting line, without the command or target.
- D. A stronger impact claim so the report reads clearly.

**Question 3 — practical next step.** Your first check for **Compile and troubleshoot assigned exploit code** gives an ambiguous or negative result. Which response best advances the assessment?

- A. Repeat the same command unchanged until it succeeds.
- B. Try the same lead against unrelated hosts.
- C. Check the assumptions and inputs, make one evidence-led adjustment, record the result, then move to another observed lead if uncertainty remains.
- D. Mark the attack path impossible without noting what was tested.

**Question 4 — troubleshooting and reporting.** While practicing **Compile and troubleshoot assigned exploit code**, a check fails or produces no useful result. What is the strongest note?

- A. “Failed.”
- B. “Not vulnerable.”
- C. “The tool is broken.”
- D. Record scope, time, command or request, relevant output, what the result does and does not establish, status (`Tried / no result` or `Untested`), and the next distinct action.

**Question 5 — integrated decision (challenge).**

A buffer-overflow pattern crashes a lab program, but EIP is unchanged. What is the best next step?

- A. Generate shellcode and assume the offset.
- B. Inspect the crash/registers and pattern coverage; determine whether the input reaches the saved return address before choosing the next test.
- C. Change the target service port.
- D. Run a kernel exploit.

### Day 27

**Calendar:** [Day 27](04-90-day-calendar.md#day-27) · **Answer and examples:** [Day 27 key](06-quiz-answers.md#day-27).

**Question 1 — command choice (starter).** For **Exploit validation and reporting**, which is the best first, bounded action in the assigned practice lab?

- A. `sha256sum exploit.c; date -Is`
- B. Run an automated exploit against every discovered host.
- C. Expand the command to the entire adjacent subnet.
- D. Skip recording scope and output until a result appears.

**Question 2 — evidence interpretation.** During **Exploit validation and reporting**, a tool returns a result consistent with the current hypothesis, but it has not been independently confirmed. What should you record?

- A. The vulnerability is confirmed because the tool reported it.
- B. The exact command, target, timestamp, relevant output, and a provisional interpretation; mark the claim unconfirmed.
- C. Only the most interesting line, without the command or target.
- D. A stronger impact claim so the report reads clearly.

**Question 3 — practical next step.** Your first check for **Exploit validation and reporting** gives an ambiguous or negative result. Which response best advances the assessment?

- A. Repeat the same command unchanged until it succeeds.
- B. Try the same lead against unrelated hosts.
- C. Check the assumptions and inputs, make one evidence-led adjustment, record the result, then move to another observed lead if uncertainty remains.
- D. Mark the attack path impossible without noting what was tested.

**Question 4 — troubleshooting and reporting.** While practicing **Exploit validation and reporting**, a check fails or produces no useful result. What is the strongest note?

- A. “Failed.”
- B. “Not vulnerable.”
- C. “The tool is broken.”
- D. Record scope, time, command or request, relevant output, what the result does and does not establish, status (`Tried / no result` or `Untested`), and the next distinct action.

**Question 5 — integrated decision (challenge).**

Your modified exploit works once but has no recorded source URL or explanation of changes. What is missing for the report?

- A. Nothing; a successful shell is enough.
- B. Original source reference, modified code, exact changes and reasons, invocation, and evidence.
- C. A larger screenshot.
- D. A second exploit that does the same thing.

### Day 28

**Calendar:** [Day 28](04-90-day-calendar.md#day-28) · **Answer and examples:** [Day 28 key](06-quiz-answers.md#day-28).

**Question 1 — command choice (starter).** For **Weekly review and no-hint retest**, which is the best first, bounded action in the assigned practice lab?

- A. `git status --short`
- B. Run an automated exploit against every discovered host.
- C. Expand the command to the entire adjacent subnet.
- D. Skip recording scope and output until a result appears.

**Question 2 — evidence interpretation.** During **Weekly review and no-hint retest**, a tool returns a result consistent with the current hypothesis, but it has not been independently confirmed. What should you record?

- A. The vulnerability is confirmed because the tool reported it.
- B. The exact command, target, timestamp, relevant output, and a provisional interpretation; mark the claim unconfirmed.
- C. Only the most interesting line, without the command or target.
- D. A stronger impact claim so the report reads clearly.

**Question 3 — practical next step.** Your first check for **Weekly review and no-hint retest** gives an ambiguous or negative result. Which response best advances the assessment?

- A. Repeat the same command unchanged until it succeeds.
- B. Try the same lead against unrelated hosts.
- C. Check the assumptions and inputs, make one evidence-led adjustment, record the result, then move to another observed lead if uncertainty remains.
- D. Mark the attack path impossible without noting what was tested.

**Question 4 — troubleshooting and reporting.** While practicing **Weekly review and no-hint retest**, a check fails or produces no useful result. What is the strongest note?

- A. “Failed.”
- B. “Not vulnerable.”
- C. “The tool is broken.”
- D. Record scope, time, command or request, relevant output, what the result does and does not establish, status (`Tried / no result` or `Untested`), and the next distinct action.

**Question 5 — integrated decision (challenge).**

A candidate exploit failed because its required feature is disabled. What is the most useful status and next action?

- A. `Confirmed`; try it on a different target.
- B. `Tried / no result`; record the missing precondition and move to another evidence-backed lead.
- C. `Blocked`; rerun it unchanged.
- D. Delete the output.

### Day 29

**Calendar:** [Day 29](04-90-day-calendar.md#day-29) · **Answer and examples:** [Day 29 key](06-quiz-answers.md#day-29).

**Question 1 — command choice (starter).** For **Password-attack decision making**, which is the best first, bounded action in the assigned practice lab?

- A. `printf "Offline analysis only: %s\n" "$HASHFILE"`
- B. Run an automated exploit against every discovered host.
- C. Expand the command to the entire adjacent subnet.
- D. Skip recording scope and output until a result appears.

**Question 2 — evidence interpretation.** During **Password-attack decision making**, a tool returns a result consistent with the current hypothesis, but it has not been independently confirmed. What should you record?

- A. The vulnerability is confirmed because the tool reported it.
- B. The exact command, target, timestamp, relevant output, and a provisional interpretation; mark the claim unconfirmed.
- C. Only the most interesting line, without the command or target.
- D. A stronger impact claim so the report reads clearly.

**Question 3 — practical next step.** Your first check for **Password-attack decision making** gives an ambiguous or negative result. Which response best advances the assessment?

- A. Repeat the same command unchanged until it succeeds.
- B. Try the same lead against unrelated hosts.
- C. Check the assumptions and inputs, make one evidence-led adjustment, record the result, then move to another observed lead if uncertainty remains.
- D. Mark the attack path impossible without noting what was tested.

**Question 4 — troubleshooting and reporting.** While practicing **Password-attack decision making**, a check fails or produces no useful result. What is the strongest note?

- A. “Failed.”
- B. “Not vulnerable.”
- C. “The tool is broken.”
- D. Record scope, time, command or request, relevant output, what the result does and does not establish, status (`Tried / no result` or `Untested`), and the next distinct action.

**Question 5 — integrated decision (challenge).**

Which statement correctly distinguishes online guessing from offline cracking?

- A. Both require sending candidate passwords to the target.
- B. Offline cracking compares candidates to a recovered hash locally; online guessing submits authentication attempts to a service.
- C. Online guessing is always faster and safer.
- D. A hash match proves the credential works on every host.

### Day 30

**Calendar:** [Day 30](04-90-day-calendar.md#day-30) · **Answer and examples:** [Day 30 key](06-quiz-answers.md#day-30).

**Question 1 — command choice (starter).** For **Identify and preserve hash formats**, which is the best first, bounded action in the assigned practice lab?

- A. `hashid -m "$HASH"`
- B. Run an automated exploit against every discovered host.
- C. Expand the command to the entire adjacent subnet.
- D. Skip recording scope and output until a result appears.

**Question 2 — evidence interpretation.** During **Identify and preserve hash formats**, a tool returns a result consistent with the current hypothesis, but it has not been independently confirmed. What should you record?

- A. The vulnerability is confirmed because the tool reported it.
- B. The exact command, target, timestamp, relevant output, and a provisional interpretation; mark the claim unconfirmed.
- C. Only the most interesting line, without the command or target.
- D. A stronger impact claim so the report reads clearly.

**Question 3 — practical next step.** Your first check for **Identify and preserve hash formats** gives an ambiguous or negative result. Which response best advances the assessment?

- A. Repeat the same command unchanged until it succeeds.
- B. Try the same lead against unrelated hosts.
- C. Check the assumptions and inputs, make one evidence-led adjustment, record the result, then move to another observed lead if uncertainty remains.
- D. Mark the attack path impossible without noting what was tested.

**Question 4 — troubleshooting and reporting.** While practicing **Identify and preserve hash formats**, a check fails or produces no useful result. What is the strongest note?

- A. “Failed.”
- B. “Not vulnerable.”
- C. “The tool is broken.”
- D. Record scope, time, command or request, relevant output, what the result does and does not establish, status (`Tried / no result` or `Untested`), and the next distinct action.

**Question 5 — integrated decision (challenge).**

A hash is 32 hexadecimal characters. What is the strongest format conclusion?

- A. It is definitely MD5.
- B. Length and alphabet suggest candidates but do not identify the format; use source/context and format tools.
- C. It is an NTLM hash and can be passed to any service.
- D. It is encrypted, not hashed.

## Days 31–60

### Day 31

**Calendar:** [Day 31](04-90-day-calendar.md#day-31) · **Answer and examples:** [Day 31 key](06-quiz-answers.md#day-31).

**Question 1 — command choice (starter).** For **Wordlist selection and mutation**, which is the best first, bounded action in the assigned practice lab?

- A. `wc -l "$WORDLIST"; head -n 5 "$WORDLIST"`
- B. Run an automated exploit against every discovered host.
- C. Expand the command to the entire adjacent subnet.
- D. Skip recording scope and output until a result appears.

**Question 2 — evidence interpretation.** During **Wordlist selection and mutation**, a tool returns a result consistent with the current hypothesis, but it has not been independently confirmed. What should you record?

- A. The vulnerability is confirmed because the tool reported it.
- B. The exact command, target, timestamp, relevant output, and a provisional interpretation; mark the claim unconfirmed.
- C. Only the most interesting line, without the command or target.
- D. A stronger impact claim so the report reads clearly.

**Question 3 — practical next step.** Your first check for **Wordlist selection and mutation** gives an ambiguous or negative result. Which response best advances the assessment?

- A. Repeat the same command unchanged until it succeeds.
- B. Try the same lead against unrelated hosts.
- C. Check the assumptions and inputs, make one evidence-led adjustment, record the result, then move to another observed lead if uncertainty remains.
- D. Mark the attack path impossible without noting what was tested.

**Question 4 — troubleshooting and reporting.** While practicing **Wordlist selection and mutation**, a check fails or produces no useful result. What is the strongest note?

- A. “Failed.”
- B. “Not vulnerable.”
- C. “The tool is broken.”
- D. Record scope, time, command or request, relevant output, what the result does and does not establish, status (`Tried / no result` or `Untested`), and the next distinct action.

**Question 5 — integrated decision (challenge).**

Which wordlist choice is most defensible for a lab content-discovery check?

- A. The largest available list at maximum threads.
- B. A small list matched to observed application clues, with a low rate and response baseline.
- C. A password list sent to the login form.
- D. A username list against every host.

### Day 32

**Calendar:** [Day 32](04-90-day-calendar.md#day-32) · **Answer and examples:** [Day 32 key](06-quiz-answers.md#day-32).

**Question 1 — command choice (starter).** For **Offline hash cracking**, which is the best first, bounded action in the assigned practice lab?

- A. `john --show --format="$FORMAT" "$HASHFILE"`
- B. Run an automated exploit against every discovered host.
- C. Expand the command to the entire adjacent subnet.
- D. Skip recording scope and output until a result appears.

**Question 2 — evidence interpretation.** During **Offline hash cracking**, a tool returns a result consistent with the current hypothesis, but it has not been independently confirmed. What should you record?

- A. The vulnerability is confirmed because the tool reported it.
- B. The exact command, target, timestamp, relevant output, and a provisional interpretation; mark the claim unconfirmed.
- C. Only the most interesting line, without the command or target.
- D. A stronger impact claim so the report reads clearly.

**Question 3 — practical next step.** Your first check for **Offline hash cracking** gives an ambiguous or negative result. Which response best advances the assessment?

- A. Repeat the same command unchanged until it succeeds.
- B. Try the same lead against unrelated hosts.
- C. Check the assumptions and inputs, make one evidence-led adjustment, record the result, then move to another observed lead if uncertainty remains.
- D. Mark the attack path impossible without noting what was tested.

**Question 4 — troubleshooting and reporting.** While practicing **Offline hash cracking**, a check fails or produces no useful result. What is the strongest note?

- A. “Failed.”
- B. “Not vulnerable.”
- C. “The tool is broken.”
- D. Record scope, time, command or request, relevant output, what the result does and does not establish, status (`Tried / no result` or `Untested`), and the next distinct action.

**Question 5 — integrated decision (challenge).**

John reports no crack for an input hash. What should you check first?

- A. Whether the file is private and the hash format/mode is correct.
- B. Whether the target is vulnerable to SMB.
- C. Whether the password is in a browser cache.
- D. Whether to spray all accounts.

### Day 33

**Calendar:** [Day 33](04-90-day-calendar.md#day-33) · **Answer and examples:** [Day 33 key](06-quiz-answers.md#day-33).

**Question 1 — command choice (starter).** For **SSH key and password-manager formats**, which is the best first, bounded action in the assigned practice lab?

- A. `file "$KEYFILE"; ssh-keygen -lf "$KEYFILE"`
- B. Run an automated exploit against every discovered host.
- C. Expand the command to the entire adjacent subnet.
- D. Skip recording scope and output until a result appears.

**Question 2 — evidence interpretation.** During **SSH key and password-manager formats**, a tool returns a result consistent with the current hypothesis, but it has not been independently confirmed. What should you record?

- A. The vulnerability is confirmed because the tool reported it.
- B. The exact command, target, timestamp, relevant output, and a provisional interpretation; mark the claim unconfirmed.
- C. Only the most interesting line, without the command or target.
- D. A stronger impact claim so the report reads clearly.

**Question 3 — practical next step.** Your first check for **SSH key and password-manager formats** gives an ambiguous or negative result. Which response best advances the assessment?

- A. Repeat the same command unchanged until it succeeds.
- B. Try the same lead against unrelated hosts.
- C. Check the assumptions and inputs, make one evidence-led adjustment, record the result, then move to another observed lead if uncertainty remains.
- D. Mark the attack path impossible without noting what was tested.

**Question 4 — troubleshooting and reporting.** While practicing **SSH key and password-manager formats**, a check fails or produces no useful result. What is the strongest note?

- A. “Failed.”
- B. “Not vulnerable.”
- C. “The tool is broken.”
- D. Record scope, time, command or request, relevant output, what the result does and does not establish, status (`Tried / no result` or `Untested`), and the next distinct action.

**Question 5 — integrated decision (challenge).**

You found a private SSH key in an authorized lab file. Which action best protects it?

- A. Paste it into the public report for reproducibility.
- B. Store it in the private host folder with restrictive permissions; record a redacted evidence reference.
- C. Add it to a Git branch.
- D. Put it in the command transcript.

### Day 34

**Calendar:** [Day 34](04-90-day-calendar.md#day-34) · **Answer and examples:** [Day 34 key](06-quiz-answers.md#day-34).

**Question 1 — command choice (starter).** For **Windows authentication and Kerberos hash concepts**, which is the best first, bounded action in the assigned practice lab?

- A. `impacket-GetNPUsers -h`
- B. Run an automated exploit against every discovered host.
- C. Expand the command to the entire adjacent subnet.
- D. Skip recording scope and output until a result appears.

**Question 2 — evidence interpretation.** During **Windows authentication and Kerberos hash concepts**, a tool returns a result consistent with the current hypothesis, but it has not been independently confirmed. What should you record?

- A. The vulnerability is confirmed because the tool reported it.
- B. The exact command, target, timestamp, relevant output, and a provisional interpretation; mark the claim unconfirmed.
- C. Only the most interesting line, without the command or target.
- D. A stronger impact claim so the report reads clearly.

**Question 3 — practical next step.** Your first check for **Windows authentication and Kerberos hash concepts** gives an ambiguous or negative result. Which response best advances the assessment?

- A. Repeat the same command unchanged until it succeeds.
- B. Try the same lead against unrelated hosts.
- C. Check the assumptions and inputs, make one evidence-led adjustment, record the result, then move to another observed lead if uncertainty remains.
- D. Mark the attack path impossible without noting what was tested.

**Question 4 — troubleshooting and reporting.** While practicing **Windows authentication and Kerberos hash concepts**, a check fails or produces no useful result. What is the strongest note?

- A. “Failed.”
- B. “Not vulnerable.”
- C. “The tool is broken.”
- D. Record scope, time, command or request, relevant output, what the result does and does not establish, status (`Tried / no result` or `Untested`), and the next distinct action.

**Question 5 — integrated decision (challenge).**

An AS-REP response hash is recovered. Which next statement is correct?

- A. A user password has been recovered.
- B. The response is sensitive offline-cracking material; identify its format and crack locally if authorized.
- C. The user has authenticated successfully.
- D. The hash can be used as an NTLM hash.

### Day 35

**Calendar:** [Day 35](04-90-day-calendar.md#day-35) · **Answer and examples:** [Day 35 key](06-quiz-answers.md#day-35).

**Question 1 — command choice (starter).** For **AV learning boundaries and weekly review**, which is the best first, bounded action in the assigned practice lab?

- A. `Get-ComputerInfo | Select-Object WindowsProductName,OsVersion`
- B. Run an automated exploit against every discovered host.
- C. Expand the command to the entire adjacent subnet.
- D. Skip recording scope and output until a result appears.

**Question 2 — evidence interpretation.** During **AV learning boundaries and weekly review**, a tool returns a result consistent with the current hypothesis, but it has not been independently confirmed. What should you record?

- A. The vulnerability is confirmed because the tool reported it.
- B. The exact command, target, timestamp, relevant output, and a provisional interpretation; mark the claim unconfirmed.
- C. Only the most interesting line, without the command or target.
- D. A stronger impact claim so the report reads clearly.

**Question 3 — practical next step.** Your first check for **AV learning boundaries and weekly review** gives an ambiguous or negative result. Which response best advances the assessment?

- A. Repeat the same command unchanged until it succeeds.
- B. Try the same lead against unrelated hosts.
- C. Check the assumptions and inputs, make one evidence-led adjustment, record the result, then move to another observed lead if uncertainty remains.
- D. Mark the attack path impossible without noting what was tested.

**Question 4 — troubleshooting and reporting.** While practicing **AV learning boundaries and weekly review**, a check fails or produces no useful result. What is the strongest note?

- A. “Failed.”
- B. “Not vulnerable.”
- C. “The tool is broken.”
- D. Record scope, time, command or request, relevant output, what the result does and does not establish, status (`Tried / no result` or `Untested`), and the next distinct action.

**Question 5 — integrated decision (challenge).**

The course includes AV evasion. Which exam-preparation conclusion is safest?

- A. Any course topic is automatically permitted during the exam.
- B. Learn it in the isolated course lab and verify the exact tool/action against current rules before any exam use.
- C. Use a public evasion framework because it is common.
- D. Disable endpoint protection on exam targets.

### Day 36

**Calendar:** [Day 36](04-90-day-calendar.md#day-36) · **Answer and examples:** [Day 36 key](06-quiz-answers.md#day-36).

**Question 1 — command choice (starter).** For **Linux identity and host context**, which is the best first, bounded action in the assigned practice lab?

- A. `id; hostname; date -Is`
- B. Run an automated exploit against every discovered host.
- C. Expand the command to the entire adjacent subnet.
- D. Skip recording scope and output until a result appears.

**Question 2 — evidence interpretation.** During **Linux identity and host context**, a tool returns a result consistent with the current hypothesis, but it has not been independently confirmed. What should you record?

- A. The vulnerability is confirmed because the tool reported it.
- B. The exact command, target, timestamp, relevant output, and a provisional interpretation; mark the claim unconfirmed.
- C. Only the most interesting line, without the command or target.
- D. A stronger impact claim so the report reads clearly.

**Question 3 — practical next step.** Your first check for **Linux identity and host context** gives an ambiguous or negative result. Which response best advances the assessment?

- A. Repeat the same command unchanged until it succeeds.
- B. Try the same lead against unrelated hosts.
- C. Check the assumptions and inputs, make one evidence-led adjustment, record the result, then move to another observed lead if uncertainty remains.
- D. Mark the attack path impossible without noting what was tested.

**Question 4 — troubleshooting and reporting.** While practicing **Linux identity and host context**, a check fails or produces no useful result. What is the strongest note?

- A. “Failed.”
- B. “Not vulnerable.”
- C. “The tool is broken.”
- D. Record scope, time, command or request, relevant output, what the result does and does not establish, status (`Tried / no result` or `Untested`), and the next distinct action.

**Question 5 — integrated decision (challenge).**

After obtaining a Linux shell, which first record is most useful before escalation checks?

- A. Kernel exploit list from the internet.
- B. Timestamp, `id`, groups, hostname, OS/kernel, interfaces, and shell context.
- C. A recursive copy of `/etc`.
- D. Every readable file's contents.

### Day 37

**Calendar:** [Day 37](04-90-day-calendar.md#day-37) · **Answer and examples:** [Day 37 key](06-quiz-answers.md#day-37).

**Question 1 — command choice (starter).** For **Linux processes, network, and services**, which is the best first, bounded action in the assigned practice lab?

- A. `ps auxww; ss -lntup`
- B. Run an automated exploit against every discovered host.
- C. Expand the command to the entire adjacent subnet.
- D. Skip recording scope and output until a result appears.

**Question 2 — evidence interpretation.** During **Linux processes, network, and services**, a tool returns a result consistent with the current hypothesis, but it has not been independently confirmed. What should you record?

- A. The vulnerability is confirmed because the tool reported it.
- B. The exact command, target, timestamp, relevant output, and a provisional interpretation; mark the claim unconfirmed.
- C. Only the most interesting line, without the command or target.
- D. A stronger impact claim so the report reads clearly.

**Question 3 — practical next step.** Your first check for **Linux processes, network, and services** gives an ambiguous or negative result. Which response best advances the assessment?

- A. Repeat the same command unchanged until it succeeds.
- B. Try the same lead against unrelated hosts.
- C. Check the assumptions and inputs, make one evidence-led adjustment, record the result, then move to another observed lead if uncertainty remains.
- D. Mark the attack path impossible without noting what was tested.

**Question 4 — troubleshooting and reporting.** While practicing **Linux processes, network, and services**, a check fails or produces no useful result. What is the strongest note?

- A. “Failed.”
- B. “Not vulnerable.”
- C. “The tool is broken.”
- D. Record scope, time, command or request, relevant output, what the result does and does not establish, status (`Tried / no result` or `Untested`), and the next distinct action.

**Question 5 — integrated decision (challenge).**

`ss` shows a service listening on `127.0.0.1:8000`. What does this prove?

- A. The service is reachable from Kali.
- B. A process listens on loopback on the target; remote reachability is not established.
- C. The service is vulnerable.
- D. A tunnel is already configured.

### Day 38

**Calendar:** [Day 38](04-90-day-calendar.md#day-38) · **Answer and examples:** [Day 38 key](06-quiz-answers.md#day-38).

**Question 1 — command choice (starter).** For **Linux sudo, SUID, and capabilities**, which is the best first, bounded action in the assigned practice lab?

- A. `sudo -l; find / -perm -4000 -type f 2>/dev/null`
- B. Run an automated exploit against every discovered host.
- C. Expand the command to the entire adjacent subnet.
- D. Skip recording scope and output until a result appears.

**Question 2 — evidence interpretation.** During **Linux sudo, SUID, and capabilities**, a tool returns a result consistent with the current hypothesis, but it has not been independently confirmed. What should you record?

- A. The vulnerability is confirmed because the tool reported it.
- B. The exact command, target, timestamp, relevant output, and a provisional interpretation; mark the claim unconfirmed.
- C. Only the most interesting line, without the command or target.
- D. A stronger impact claim so the report reads clearly.

**Question 3 — practical next step.** Your first check for **Linux sudo, SUID, and capabilities** gives an ambiguous or negative result. Which response best advances the assessment?

- A. Repeat the same command unchanged until it succeeds.
- B. Try the same lead against unrelated hosts.
- C. Check the assumptions and inputs, make one evidence-led adjustment, record the result, then move to another observed lead if uncertainty remains.
- D. Mark the attack path impossible without noting what was tested.

**Question 4 — troubleshooting and reporting.** While practicing **Linux sudo, SUID, and capabilities**, a check fails or produces no useful result. What is the strongest note?

- A. “Failed.”
- B. “Not vulnerable.”
- C. “The tool is broken.”
- D. Record scope, time, command or request, relevant output, what the result does and does not establish, status (`Tried / no result` or `Untested`), and the next distinct action.

**Question 5 — integrated decision (challenge).**

A SUID executable appears in a search. Which missing fact most affects whether it is an escalation lead?

- A. Its filename is short.
- B. The current user's ability to invoke it, its owner/mode, mount context, version, and behavior.
- C. The public popularity of its package.
- D. Whether it uses TCP.

### Day 39

**Calendar:** [Day 39](04-90-day-calendar.md#day-39) · **Answer and examples:** [Day 39 key](06-quiz-answers.md#day-39).

**Question 1 — command choice (starter).** For **Linux scheduled tasks and writable paths**, which is the best first, bounded action in the assigned practice lab?

- A. `find /etc/cron* -maxdepth 2 -type f -ls 2>/dev/null`
- B. Run an automated exploit against every discovered host.
- C. Expand the command to the entire adjacent subnet.
- D. Skip recording scope and output until a result appears.

**Question 2 — evidence interpretation.** During **Linux scheduled tasks and writable paths**, a tool returns a result consistent with the current hypothesis, but it has not been independently confirmed. What should you record?

- A. The vulnerability is confirmed because the tool reported it.
- B. The exact command, target, timestamp, relevant output, and a provisional interpretation; mark the claim unconfirmed.
- C. Only the most interesting line, without the command or target.
- D. A stronger impact claim so the report reads clearly.

**Question 3 — practical next step.** Your first check for **Linux scheduled tasks and writable paths** gives an ambiguous or negative result. Which response best advances the assessment?

- A. Repeat the same command unchanged until it succeeds.
- B. Try the same lead against unrelated hosts.
- C. Check the assumptions and inputs, make one evidence-led adjustment, record the result, then move to another observed lead if uncertainty remains.
- D. Mark the attack path impossible without noting what was tested.

**Question 4 — troubleshooting and reporting.** While practicing **Linux scheduled tasks and writable paths**, a check fails or produces no useful result. What is the strongest note?

- A. “Failed.”
- B. “Not vulnerable.”
- C. “The tool is broken.”
- D. Record scope, time, command or request, relevant output, what the result does and does not establish, status (`Tried / no result` or `Untested`), and the next distinct action.

**Question 5 — integrated decision (challenge).**

A root cron job calls `/opt/app/run.sh`; your user can write `/opt/app/notes.txt` but not `run.sh` or its directory. What is the correct conclusion?

- A. Root escalation is proven because one file is writable.
- B. The writable file is not yet linked to the root-executed path; inspect how the script uses it before claiming impact.
- C. Replace `run.sh` anyway.
- D. The cron job is irrelevant in every case.

### Day 40

**Calendar:** [Day 40](04-90-day-calendar.md#day-40) · **Answer and examples:** [Day 40 key](06-quiz-answers.md#day-40).

**Question 1 — command choice (starter).** For **Linux evidence, validation, and re-enumeration**, which is the best first, bounded action in the assigned practice lab?

- A. `id; sudo -n -l 2>&1; date -Is`
- B. Run an automated exploit against every discovered host.
- C. Expand the command to the entire adjacent subnet.
- D. Skip recording scope and output until a result appears.

**Question 2 — evidence interpretation.** During **Linux evidence, validation, and re-enumeration**, a tool returns a result consistent with the current hypothesis, but it has not been independently confirmed. What should you record?

- A. The vulnerability is confirmed because the tool reported it.
- B. The exact command, target, timestamp, relevant output, and a provisional interpretation; mark the claim unconfirmed.
- C. Only the most interesting line, without the command or target.
- D. A stronger impact claim so the report reads clearly.

**Question 3 — practical next step.** Your first check for **Linux evidence, validation, and re-enumeration** gives an ambiguous or negative result. Which response best advances the assessment?

- A. Repeat the same command unchanged until it succeeds.
- B. Try the same lead against unrelated hosts.
- C. Check the assumptions and inputs, make one evidence-led adjustment, record the result, then move to another observed lead if uncertainty remains.
- D. Mark the attack path impossible without noting what was tested.

**Question 4 — troubleshooting and reporting.** While practicing **Linux evidence, validation, and re-enumeration**, a check fails or produces no useful result. What is the strongest note?

- A. “Failed.”
- B. “Not vulnerable.”
- C. “The tool is broken.”
- D. Record scope, time, command or request, relevant output, what the result does and does not establish, status (`Tried / no result` or `Untested`), and the next distinct action.

**Question 5 — integrated decision (challenge).**

After a lab privilege change, what is the most important immediate action?

- A. Continue with the old user's enumeration.
- B. Recheck identity and access, then repeat relevant enumeration in the new context.
- C. Delete earlier notes.
- D. Assume root because the exploit returned success.

### Day 41

**Calendar:** [Day 41](04-90-day-calendar.md#day-41) · **Answer and examples:** [Day 41 key](06-quiz-answers.md#day-41).

**Question 1 — command choice (starter).** For **Windows identity and host context**, which is the best first, bounded action in the assigned practice lab?

- A. `whoami /all`
- B. Run an automated exploit against every discovered host.
- C. Expand the command to the entire adjacent subnet.
- D. Skip recording scope and output until a result appears.

**Question 2 — evidence interpretation.** During **Windows identity and host context**, a tool returns a result consistent with the current hypothesis, but it has not been independently confirmed. What should you record?

- A. The vulnerability is confirmed because the tool reported it.
- B. The exact command, target, timestamp, relevant output, and a provisional interpretation; mark the claim unconfirmed.
- C. Only the most interesting line, without the command or target.
- D. A stronger impact claim so the report reads clearly.

**Question 3 — practical next step.** Your first check for **Windows identity and host context** gives an ambiguous or negative result. Which response best advances the assessment?

- A. Repeat the same command unchanged until it succeeds.
- B. Try the same lead against unrelated hosts.
- C. Check the assumptions and inputs, make one evidence-led adjustment, record the result, then move to another observed lead if uncertainty remains.
- D. Mark the attack path impossible without noting what was tested.

**Question 4 — troubleshooting and reporting.** While practicing **Windows identity and host context**, a check fails or produces no useful result. What is the strongest note?

- A. “Failed.”
- B. “Not vulnerable.”
- C. “The tool is broken.”
- D. Record scope, time, command or request, relevant output, what the result does and does not establish, status (`Tried / no result` or `Untested`), and the next distinct action.

**Question 5 — integrated decision (challenge).**

`whoami /groups` lists Administrators, but `whoami /priv` shows a filtered token. Which interpretation is best?

- A. Full administrator rights are proven.
- B. Group membership alone does not prove an effective elevated token; inspect token privileges and verify the required access.
- C. The host is a domain controller.
- D. WinRM is enabled.

### Day 42

**Calendar:** [Day 42](04-90-day-calendar.md#day-42) · **Answer and examples:** [Day 42 key](06-quiz-answers.md#day-42).

**Question 1 — command choice (starter).** For **Windows services and scheduled tasks**, which is the best first, bounded action in the assigned practice lab?

- A. `Get-CimInstance Win32_Service | Select Name,StartName,State,PathName`
- B. Run an automated exploit against every discovered host.
- C. Expand the command to the entire adjacent subnet.
- D. Skip recording scope and output until a result appears.

**Question 2 — evidence interpretation.** During **Windows services and scheduled tasks**, a tool returns a result consistent with the current hypothesis, but it has not been independently confirmed. What should you record?

- A. The vulnerability is confirmed because the tool reported it.
- B. The exact command, target, timestamp, relevant output, and a provisional interpretation; mark the claim unconfirmed.
- C. Only the most interesting line, without the command or target.
- D. A stronger impact claim so the report reads clearly.

**Question 3 — practical next step.** Your first check for **Windows services and scheduled tasks** gives an ambiguous or negative result. Which response best advances the assessment?

- A. Repeat the same command unchanged until it succeeds.
- B. Try the same lead against unrelated hosts.
- C. Check the assumptions and inputs, make one evidence-led adjustment, record the result, then move to another observed lead if uncertainty remains.
- D. Mark the attack path impossible without noting what was tested.

**Question 4 — troubleshooting and reporting.** While practicing **Windows services and scheduled tasks**, a check fails or produces no useful result. What is the strongest note?

- A. “Failed.”
- B. “Not vulnerable.”
- C. “The tool is broken.”
- D. Record scope, time, command or request, relevant output, what the result does and does not establish, status (`Tried / no result` or `Untested`), and the next distinct action.

**Question 5 — integrated decision (challenge).**

A Windows service's binary path has a space and is unquoted. What additional evidence is needed before calling it exploitable?

- A. The service name is unusual.
- B. The relevant candidate path is writable by the current user and the service runs with a useful account/trigger.
- C. The service starts automatically.
- D. The OS is Windows.

### Day 43

**Calendar:** [Day 43](04-90-day-calendar.md#day-43) · **Answer and examples:** [Day 43 key](06-quiz-answers.md#day-43).

**Question 1 — command choice (starter).** For **Local port forwarding**, which is the best first, bounded action in the assigned practice lab?

- A. `ssh -N -L 127.0.0.1:LOCAL_PORT:DEST:DEST_PORT USER@JUMP`
- B. Run an automated exploit against every discovered host.
- C. Expand the command to the entire adjacent subnet.
- D. Skip recording scope and output until a result appears.

**Question 2 — evidence interpretation.** During **Local port forwarding**, a tool returns a result consistent with the current hypothesis, but it has not been independently confirmed. What should you record?

- A. The vulnerability is confirmed because the tool reported it.
- B. The exact command, target, timestamp, relevant output, and a provisional interpretation; mark the claim unconfirmed.
- C. Only the most interesting line, without the command or target.
- D. A stronger impact claim so the report reads clearly.

**Question 3 — practical next step.** Your first check for **Local port forwarding** gives an ambiguous or negative result. Which response best advances the assessment?

- A. Repeat the same command unchanged until it succeeds.
- B. Try the same lead against unrelated hosts.
- C. Check the assumptions and inputs, make one evidence-led adjustment, record the result, then move to another observed lead if uncertainty remains.
- D. Mark the attack path impossible without noting what was tested.

**Question 4 — troubleshooting and reporting.** While practicing **Local port forwarding**, a check fails or produces no useful result. What is the strongest note?

- A. “Failed.”
- B. “Not vulnerable.”
- C. “The tool is broken.”
- D. Record scope, time, command or request, relevant output, what the result does and does not establish, status (`Tried / no result` or `Untested`), and the next distinct action.

**Question 5 — integrated decision (challenge).**

An SSH `-L` forward is running and `curl` reaches the service. What has been established?

- A. The backend service is vulnerable.
- B. The configured TCP path reaches an application response through the pivot; application vulnerability remains separate.
- C. The pivot host is compromised as root.
- D. All internal hosts are in scope.

### Day 44

**Calendar:** [Day 44](04-90-day-calendar.md#day-44) · **Answer and examples:** [Day 44 key](06-quiz-answers.md#day-44).

**Question 1 — command choice (starter).** For **Dynamic forwarding and proxy behavior**, which is the best first, bounded action in the assigned practice lab?

- A. `ssh -N -D 127.0.0.1:1080 USER@JUMP`
- B. Run an automated exploit against every discovered host.
- C. Expand the command to the entire adjacent subnet.
- D. Skip recording scope and output until a result appears.

**Question 2 — evidence interpretation.** During **Dynamic forwarding and proxy behavior**, a tool returns a result consistent with the current hypothesis, but it has not been independently confirmed. What should you record?

- A. The vulnerability is confirmed because the tool reported it.
- B. The exact command, target, timestamp, relevant output, and a provisional interpretation; mark the claim unconfirmed.
- C. Only the most interesting line, without the command or target.
- D. A stronger impact claim so the report reads clearly.

**Question 3 — practical next step.** Your first check for **Dynamic forwarding and proxy behavior** gives an ambiguous or negative result. Which response best advances the assessment?

- A. Repeat the same command unchanged until it succeeds.
- B. Try the same lead against unrelated hosts.
- C. Check the assumptions and inputs, make one evidence-led adjustment, record the result, then move to another observed lead if uncertainty remains.
- D. Mark the attack path impossible without noting what was tested.

**Question 4 — troubleshooting and reporting.** While practicing **Dynamic forwarding and proxy behavior**, a check fails or produces no useful result. What is the strongest note?

- A. “Failed.”
- B. “Not vulnerable.”
- C. “The tool is broken.”
- D. Record scope, time, command or request, relevant output, what the result does and does not establish, status (`Tried / no result` or `Untested`), and the next distinct action.

**Question 5 — integrated decision (challenge).**

With a SOCKS proxy, a hostname resolves to Kali's public DNS answer rather than the lab's internal address. What should you check?

- A. Use a subnet scan to find the service.
- B. Determine whether name resolution occurs locally or remotely and configure only the lab's confirmed name resolution path.
- C. Turn off DNS globally.
- D. Replace the hostname with a guessed IP.

### Day 45

**Calendar:** [Day 45](04-90-day-calendar.md#day-45) · **Answer and examples:** [Day 45 key](06-quiz-answers.md#day-45).

**Question 1 — command choice (starter).** For **Windows-native forwarding concepts**, which is the best first, bounded action in the assigned practice lab?

- A. `netsh interface portproxy show all`
- B. Run an automated exploit against every discovered host.
- C. Expand the command to the entire adjacent subnet.
- D. Skip recording scope and output until a result appears.

**Question 2 — evidence interpretation.** During **Windows-native forwarding concepts**, a tool returns a result consistent with the current hypothesis, but it has not been independently confirmed. What should you record?

- A. The vulnerability is confirmed because the tool reported it.
- B. The exact command, target, timestamp, relevant output, and a provisional interpretation; mark the claim unconfirmed.
- C. Only the most interesting line, without the command or target.
- D. A stronger impact claim so the report reads clearly.

**Question 3 — practical next step.** Your first check for **Windows-native forwarding concepts** gives an ambiguous or negative result. Which response best advances the assessment?

- A. Repeat the same command unchanged until it succeeds.
- B. Try the same lead against unrelated hosts.
- C. Check the assumptions and inputs, make one evidence-led adjustment, record the result, then move to another observed lead if uncertainty remains.
- D. Mark the attack path impossible without noting what was tested.

**Question 4 — troubleshooting and reporting.** While practicing **Windows-native forwarding concepts**, a check fails or produces no useful result. What is the strongest note?

- A. “Failed.”
- B. “Not vulnerable.”
- C. “The tool is broken.”
- D. Record scope, time, command or request, relevant output, what the result does and does not establish, status (`Tried / no result` or `Untested`), and the next distinct action.

**Question 5 — integrated decision (challenge).**

Before adding a Windows `portproxy` rule, which information should be recorded?

- A. Only the local port.
- B. Listener address/port, destination address/port, route justification, scope, and teardown method.
- C. All reachable subnets.
- D. The password of the pivot account in the command history.

### Day 46

**Calendar:** [Day 46](04-90-day-calendar.md#day-46) · **Answer and examples:** [Day 46 key](06-quiz-answers.md#day-46).

**Question 1 — command choice (starter).** For **Socat and one-port relay**, which is the best first, bounded action in the assigned practice lab?

- A. `socat -V`
- B. Run an automated exploit against every discovered host.
- C. Expand the command to the entire adjacent subnet.
- D. Skip recording scope and output until a result appears.

**Question 2 — evidence interpretation.** During **Socat and one-port relay**, a tool returns a result consistent with the current hypothesis, but it has not been independently confirmed. What should you record?

- A. The vulnerability is confirmed because the tool reported it.
- B. The exact command, target, timestamp, relevant output, and a provisional interpretation; mark the claim unconfirmed.
- C. Only the most interesting line, without the command or target.
- D. A stronger impact claim so the report reads clearly.

**Question 3 — practical next step.** Your first check for **Socat and one-port relay** gives an ambiguous or negative result. Which response best advances the assessment?

- A. Repeat the same command unchanged until it succeeds.
- B. Try the same lead against unrelated hosts.
- C. Check the assumptions and inputs, make one evidence-led adjustment, record the result, then move to another observed lead if uncertainty remains.
- D. Mark the attack path impossible without noting what was tested.

**Question 4 — troubleshooting and reporting.** While practicing **Socat and one-port relay**, a check fails or produces no useful result. What is the strongest note?

- A. “Failed.”
- B. “Not vulnerable.”
- C. “The tool is broken.”
- D. Record scope, time, command or request, relevant output, what the result does and does not establish, status (`Tried / no result` or `Untested`), and the next distinct action.

**Question 5 — integrated decision (challenge).**

A relay binds to `0.0.0.0` when you intended a local-only test. What is the right response?

- A. Leave it running; the port is not a vulnerability.
- B. Stop it, correct the bind address, verify the listener, and document the cleanup.
- C. Increase the port range.
- D. Add a public firewall rule.

### Day 47

**Calendar:** [Day 47](04-90-day-calendar.md#day-47) · **Answer and examples:** [Day 47 key](06-quiz-answers.md#day-47).

**Question 1 — command choice (starter).** For **Validate names, routes, and service reachability**, which is the best first, bounded action in the assigned practice lab?

- A. `ip route; getent hosts "$NAME"`
- B. Run an automated exploit against every discovered host.
- C. Expand the command to the entire adjacent subnet.
- D. Skip recording scope and output until a result appears.

**Question 2 — evidence interpretation.** During **Validate names, routes, and service reachability**, a tool returns a result consistent with the current hypothesis, but it has not been independently confirmed. What should you record?

- A. The vulnerability is confirmed because the tool reported it.
- B. The exact command, target, timestamp, relevant output, and a provisional interpretation; mark the claim unconfirmed.
- C. Only the most interesting line, without the command or target.
- D. A stronger impact claim so the report reads clearly.

**Question 3 — practical next step.** Your first check for **Validate names, routes, and service reachability** gives an ambiguous or negative result. Which response best advances the assessment?

- A. Repeat the same command unchanged until it succeeds.
- B. Try the same lead against unrelated hosts.
- C. Check the assumptions and inputs, make one evidence-led adjustment, record the result, then move to another observed lead if uncertainty remains.
- D. Mark the attack path impossible without noting what was tested.

**Question 4 — troubleshooting and reporting.** While practicing **Validate names, routes, and service reachability**, a check fails or produces no useful result. What is the strongest note?

- A. “Failed.”
- B. “Not vulnerable.”
- C. “The tool is broken.”
- D. Record scope, time, command or request, relevant output, what the result does and does not establish, status (`Tried / no result` or `Untested`), and the next distinct action.

**Question 5 — integrated decision (challenge).**

A tunneled HTTP request returns 200, but the Host header differs from the direct request. What should you test?

- A. Assume the same virtual host was reached.
- B. Preserve the expected hostname/Host header and compare the same path and response context.
- C. Scan every port through the tunnel.
- D. Use a different account.

### Day 48

**Calendar:** [Day 48](04-90-day-calendar.md#day-48) · **Answer and examples:** [Day 48 key](06-quiz-answers.md#day-48).

**Question 1 — command choice (starter).** For **Tunneling failure triage**, which is the best first, bounded action in the assigned practice lab?

- A. `ss -lntp; ip route get "$DEST_IP"`
- B. Run an automated exploit against every discovered host.
- C. Expand the command to the entire adjacent subnet.
- D. Skip recording scope and output until a result appears.

**Question 2 — evidence interpretation.** During **Tunneling failure triage**, a tool returns a result consistent with the current hypothesis, but it has not been independently confirmed. What should you record?

- A. The vulnerability is confirmed because the tool reported it.
- B. The exact command, target, timestamp, relevant output, and a provisional interpretation; mark the claim unconfirmed.
- C. Only the most interesting line, without the command or target.
- D. A stronger impact claim so the report reads clearly.

**Question 3 — practical next step.** Your first check for **Tunneling failure triage** gives an ambiguous or negative result. Which response best advances the assessment?

- A. Repeat the same command unchanged until it succeeds.
- B. Try the same lead against unrelated hosts.
- C. Check the assumptions and inputs, make one evidence-led adjustment, record the result, then move to another observed lead if uncertainty remains.
- D. Mark the attack path impossible without noting what was tested.

**Question 4 — troubleshooting and reporting.** While practicing **Tunneling failure triage**, a check fails or produces no useful result. What is the strongest note?

- A. “Failed.”
- B. “Not vulnerable.”
- C. “The tool is broken.”
- D. Record scope, time, command or request, relevant output, what the result does and does not establish, status (`Tried / no result` or `Untested`), and the next distinct action.

**Question 5 — integrated decision (challenge).**

The local tunnel port is listening, but the service request times out. Which diagnostic order is best?

- A. Reinstall the tunnel tool.
- B. Check local listener, tunnel/authentication, pivot-to-destination reachability, port, and application protocol one at a time.
- C. Increase scan rate.
- D. Try every internal IP.

### Day 49

**Calendar:** [Day 49](04-90-day-calendar.md#day-49) · **Answer and examples:** [Day 49 key](06-quiz-answers.md#day-49).

**Question 1 — command choice (starter).** For **Teardown, route diagram, and weekly review**, which is the best first, bounded action in the assigned practice lab?

- A. `ss -lntp; ip route`
- B. Run an automated exploit against every discovered host.
- C. Expand the command to the entire adjacent subnet.
- D. Skip recording scope and output until a result appears.

**Question 2 — evidence interpretation.** During **Teardown, route diagram, and weekly review**, a tool returns a result consistent with the current hypothesis, but it has not been independently confirmed. What should you record?

- A. The vulnerability is confirmed because the tool reported it.
- B. The exact command, target, timestamp, relevant output, and a provisional interpretation; mark the claim unconfirmed.
- C. Only the most interesting line, without the command or target.
- D. A stronger impact claim so the report reads clearly.

**Question 3 — practical next step.** Your first check for **Teardown, route diagram, and weekly review** gives an ambiguous or negative result. Which response best advances the assessment?

- A. Repeat the same command unchanged until it succeeds.
- B. Try the same lead against unrelated hosts.
- C. Check the assumptions and inputs, make one evidence-led adjustment, record the result, then move to another observed lead if uncertainty remains.
- D. Mark the attack path impossible without noting what was tested.

**Question 4 — troubleshooting and reporting.** While practicing **Teardown, route diagram, and weekly review**, a check fails or produces no useful result. What is the strongest note?

- A. “Failed.”
- B. “Not vulnerable.”
- C. “The tool is broken.”
- D. Record scope, time, command or request, relevant output, what the result does and does not establish, status (`Tried / no result` or `Untested`), and the next distinct action.

**Question 5 — integrated decision (challenge).**

After finishing a tunnel exercise, which cleanup is correct?

- A. Leave the tunnel active for convenience.
- B. Stop the tunnel/relay, verify the listener is gone, remove lab-only rules/files as instructed, and record the final route state.
- C. Delete the evidence.
- D. Keep the route open while testing unrelated hosts.

### Day 50

**Calendar:** [Day 50](04-90-day-calendar.md#day-50) · **Answer and examples:** [Day 50 key](06-quiz-answers.md#day-50).

**Question 1 — command choice (starter).** For **Chisel route concepts**, which is the best first, bounded action in the assigned practice lab?

- A. `chisel --help`
- B. Run an automated exploit against every discovered host.
- C. Expand the command to the entire adjacent subnet.
- D. Skip recording scope and output until a result appears.

**Question 2 — evidence interpretation.** During **Chisel route concepts**, a tool returns a result consistent with the current hypothesis, but it has not been independently confirmed. What should you record?

- A. The vulnerability is confirmed because the tool reported it.
- B. The exact command, target, timestamp, relevant output, and a provisional interpretation; mark the claim unconfirmed.
- C. Only the most interesting line, without the command or target.
- D. A stronger impact claim so the report reads clearly.

**Question 3 — practical next step.** Your first check for **Chisel route concepts** gives an ambiguous or negative result. Which response best advances the assessment?

- A. Repeat the same command unchanged until it succeeds.
- B. Try the same lead against unrelated hosts.
- C. Check the assumptions and inputs, make one evidence-led adjustment, record the result, then move to another observed lead if uncertainty remains.
- D. Mark the attack path impossible without noting what was tested.

**Question 4 — troubleshooting and reporting.** While practicing **Chisel route concepts**, a check fails or produces no useful result. What is the strongest note?

- A. “Failed.”
- B. “Not vulnerable.”
- C. “The tool is broken.”
- D. Record scope, time, command or request, relevant output, what the result does and does not establish, status (`Tried / no result` or `Untested`), and the next distinct action.

**Question 5 — integrated decision (challenge).**

Before using Chisel in a lab, what should you establish?

- A. The binary is available online.
- B. Which endpoint listens, which endpoint connects, the route, exact destination, and the tool's version/options.
- C. The entire subnet is reachable.
- D. The service is vulnerable.

### Day 51

**Calendar:** [Day 51](04-90-day-calendar.md#day-51) · **Answer and examples:** [Day 51 key](06-quiz-answers.md#day-51).

**Question 1 — command choice (starter).** For **DNS tunneling concepts**, which is the best first, bounded action in the assigned practice lab?

- A. `dnscat2 --help`
- B. Run an automated exploit against every discovered host.
- C. Expand the command to the entire adjacent subnet.
- D. Skip recording scope and output until a result appears.

**Question 2 — evidence interpretation.** During **DNS tunneling concepts**, a tool returns a result consistent with the current hypothesis, but it has not been independently confirmed. What should you record?

- A. The vulnerability is confirmed because the tool reported it.
- B. The exact command, target, timestamp, relevant output, and a provisional interpretation; mark the claim unconfirmed.
- C. Only the most interesting line, without the command or target.
- D. A stronger impact claim so the report reads clearly.

**Question 3 — practical next step.** Your first check for **DNS tunneling concepts** gives an ambiguous or negative result. Which response best advances the assessment?

- A. Repeat the same command unchanged until it succeeds.
- B. Try the same lead against unrelated hosts.
- C. Check the assumptions and inputs, make one evidence-led adjustment, record the result, then move to another observed lead if uncertainty remains.
- D. Mark the attack path impossible without noting what was tested.

**Question 4 — troubleshooting and reporting.** While practicing **DNS tunneling concepts**, a check fails or produces no useful result. What is the strongest note?

- A. “Failed.”
- B. “Not vulnerable.”
- C. “The tool is broken.”
- D. Record scope, time, command or request, relevant output, what the result does and does not establish, status (`Tried / no result` or `Untested`), and the next distinct action.

**Question 5 — integrated decision (challenge).**

Which description best characterizes DNS tunneling in a course lab?

- A. Ordinary DNS lookup that proves code execution.
- B. A lab transport that encodes data in DNS exchanges; identify participating client/server and permitted topology.
- C. A method to bypass any exam policy.
- D. A way to discover every hidden host.

### Day 52

**Calendar:** [Day 52](04-90-day-calendar.md#day-52) · **Answer and examples:** [Day 52 key](06-quiz-answers.md#day-52).

**Question 1 — command choice (starter).** For **Metasploit console and auxiliary modules**, which is the best first, bounded action in the assigned practice lab?

- A. `msfconsole -q -x "help; exit"`
- B. Run an automated exploit against every discovered host.
- C. Expand the command to the entire adjacent subnet.
- D. Skip recording scope and output until a result appears.

**Question 2 — evidence interpretation.** During **Metasploit console and auxiliary modules**, a tool returns a result consistent with the current hypothesis, but it has not been independently confirmed. What should you record?

- A. The vulnerability is confirmed because the tool reported it.
- B. The exact command, target, timestamp, relevant output, and a provisional interpretation; mark the claim unconfirmed.
- C. Only the most interesting line, without the command or target.
- D. A stronger impact claim so the report reads clearly.

**Question 3 — practical next step.** Your first check for **Metasploit console and auxiliary modules** gives an ambiguous or negative result. Which response best advances the assessment?

- A. Repeat the same command unchanged until it succeeds.
- B. Try the same lead against unrelated hosts.
- C. Check the assumptions and inputs, make one evidence-led adjustment, record the result, then move to another observed lead if uncertainty remains.
- D. Mark the attack path impossible without noting what was tested.

**Question 4 — troubleshooting and reporting.** While practicing **Metasploit console and auxiliary modules**, a check fails or produces no useful result. What is the strongest note?

- A. “Failed.”
- B. “Not vulnerable.”
- C. “The tool is broken.”
- D. Record scope, time, command or request, relevant output, what the result does and does not establish, status (`Tried / no result` or `Untested`), and the next distinct action.

**Question 5 — integrated decision (challenge).**

An auxiliary module's `check` reports “appears vulnerable.” What does that result mean?

- A. Exploitation is guaranteed.
- B. The module's check condition matched; independently validate the vulnerability and understand the exam restrictions.
- C. A shell was obtained.
- D. The module is permitted on every exam host.

### Day 53

**Calendar:** [Day 53](04-90-day-calendar.md#day-53) · **Answer and examples:** [Day 53 key](06-quiz-answers.md#day-53).

**Question 1 — command choice (starter).** For **Exploit modules and one-target restriction**, which is the best first, bounded action in the assigned practice lab?

- A. `msfconsole -q -x "search type:exploit name:PRODUCT; exit"`
- B. Run an automated exploit against every discovered host.
- C. Expand the command to the entire adjacent subnet.
- D. Skip recording scope and output until a result appears.

**Question 2 — evidence interpretation.** During **Exploit modules and one-target restriction**, a tool returns a result consistent with the current hypothesis, but it has not been independently confirmed. What should you record?

- A. The vulnerability is confirmed because the tool reported it.
- B. The exact command, target, timestamp, relevant output, and a provisional interpretation; mark the claim unconfirmed.
- C. Only the most interesting line, without the command or target.
- D. A stronger impact claim so the report reads clearly.

**Question 3 — practical next step.** Your first check for **Exploit modules and one-target restriction** gives an ambiguous or negative result. Which response best advances the assessment?

- A. Repeat the same command unchanged until it succeeds.
- B. Try the same lead against unrelated hosts.
- C. Check the assumptions and inputs, make one evidence-led adjustment, record the result, then move to another observed lead if uncertainty remains.
- D. Mark the attack path impossible without noting what was tested.

**Question 4 — troubleshooting and reporting.** While practicing **Exploit modules and one-target restriction**, a check fails or produces no useful result. What is the strongest note?

- A. “Failed.”
- B. “Not vulnerable.”
- C. “The tool is broken.”
- D. Record scope, time, command or request, relevant output, what the result does and does not establish, status (`Tried / no result` or `Untested`), and the next distinct action.

**Question 5 — integrated decision (challenge).**

You use Metasploit's `check` against two possible exam targets, then choose one. What is the problem?

- A. `check` is always read-only, so there is no problem.
- B. The one-target restriction applies to modules, including checks; testing multiple targets can violate the guide.
- C. The tool automatically selects a target.
- D. Only Meterpreter has restrictions.

### Day 54

**Calendar:** [Day 54](04-90-day-calendar.md#day-54) · **Answer and examples:** [Day 54 key](06-quiz-answers.md#day-54).

**Question 1 — command choice (starter).** For **Payload stages and session evidence**, which is the best first, bounded action in the assigned practice lab?

- A. `msfvenom --list formats`
- B. Run an automated exploit against every discovered host.
- C. Expand the command to the entire adjacent subnet.
- D. Skip recording scope and output until a result appears.

**Question 2 — evidence interpretation.** During **Payload stages and session evidence**, a tool returns a result consistent with the current hypothesis, but it has not been independently confirmed. What should you record?

- A. The vulnerability is confirmed because the tool reported it.
- B. The exact command, target, timestamp, relevant output, and a provisional interpretation; mark the claim unconfirmed.
- C. Only the most interesting line, without the command or target.
- D. A stronger impact claim so the report reads clearly.

**Question 3 — practical next step.** Your first check for **Payload stages and session evidence** gives an ambiguous or negative result. Which response best advances the assessment?

- A. Repeat the same command unchanged until it succeeds.
- B. Try the same lead against unrelated hosts.
- C. Check the assumptions and inputs, make one evidence-led adjustment, record the result, then move to another observed lead if uncertainty remains.
- D. Mark the attack path impossible without noting what was tested.

**Question 4 — troubleshooting and reporting.** While practicing **Payload stages and session evidence**, a check fails or produces no useful result. What is the strongest note?

- A. “Failed.”
- B. “Not vulnerable.”
- C. “The tool is broken.”
- D. Record scope, time, command or request, relevant output, what the result does and does not establish, status (`Tried / no result` or `Untested`), and the next distinct action.

**Question 5 — integrated decision (challenge).**

Which factors matter when choosing a payload in a course lab?

- A. Target OS/architecture, staged behavior, callback direction/reachability, and listener compatibility.
- B. Only the payload name.
- C. Whether it bypasses AV.
- D. The number of sessions already open.

### Day 55

**Calendar:** [Day 55](04-90-day-calendar.md#day-55) · **Answer and examples:** [Day 55 key](06-quiz-answers.md#day-55).

**Question 1 — command choice (starter).** For **Resource scripts and automation boundaries**, which is the best first, bounded action in the assigned practice lab?

- A. `msfconsole -q -x "help resource; exit"`
- B. Run an automated exploit against every discovered host.
- C. Expand the command to the entire adjacent subnet.
- D. Skip recording scope and output until a result appears.

**Question 2 — evidence interpretation.** During **Resource scripts and automation boundaries**, a tool returns a result consistent with the current hypothesis, but it has not been independently confirmed. What should you record?

- A. The vulnerability is confirmed because the tool reported it.
- B. The exact command, target, timestamp, relevant output, and a provisional interpretation; mark the claim unconfirmed.
- C. Only the most interesting line, without the command or target.
- D. A stronger impact claim so the report reads clearly.

**Question 3 — practical next step.** Your first check for **Resource scripts and automation boundaries** gives an ambiguous or negative result. Which response best advances the assessment?

- A. Repeat the same command unchanged until it succeeds.
- B. Try the same lead against unrelated hosts.
- C. Check the assumptions and inputs, make one evidence-led adjustment, record the result, then move to another observed lead if uncertainty remains.
- D. Mark the attack path impossible without noting what was tested.

**Question 4 — troubleshooting and reporting.** While practicing **Resource scripts and automation boundaries**, a check fails or produces no useful result. What is the strongest note?

- A. “Failed.”
- B. “Not vulnerable.”
- C. “The tool is broken.”
- D. Record scope, time, command or request, relevant output, what the result does and does not establish, status (`Tried / no result` or `Untested`), and the next distinct action.

**Question 5 — integrated decision (challenge).**

A resource script contains `use exploit`, `set RHOSTS`, and `run`. What is the best classification?

- A. Harmless note-taking automation.
- B. Automated exploitation behavior; inspect and do not treat it as an exam-safe helper.
- C. A report template.
- D. A passive scan.

### Day 56

**Calendar:** [Day 56](04-90-day-calendar.md#day-56) · **Answer and examples:** [Day 56 key](06-quiz-answers.md#day-56).

**Question 1 — command choice (starter).** For **Compare manual and framework evidence**, which is the best first, bounded action in the assigned practice lab?

- A. `nmap -Pn -n -sV -p "$PORT" -oN evidence/service.txt "$TARGET"`
- B. Run an automated exploit against every discovered host.
- C. Expand the command to the entire adjacent subnet.
- D. Skip recording scope and output until a result appears.

**Question 2 — evidence interpretation.** During **Compare manual and framework evidence**, a tool returns a result consistent with the current hypothesis, but it has not been independently confirmed. What should you record?

- A. The vulnerability is confirmed because the tool reported it.
- B. The exact command, target, timestamp, relevant output, and a provisional interpretation; mark the claim unconfirmed.
- C. Only the most interesting line, without the command or target.
- D. A stronger impact claim so the report reads clearly.

**Question 3 — practical next step.** Your first check for **Compare manual and framework evidence** gives an ambiguous or negative result. Which response best advances the assessment?

- A. Repeat the same command unchanged until it succeeds.
- B. Try the same lead against unrelated hosts.
- C. Check the assumptions and inputs, make one evidence-led adjustment, record the result, then move to another observed lead if uncertainty remains.
- D. Mark the attack path impossible without noting what was tested.

**Question 4 — troubleshooting and reporting.** While practicing **Compare manual and framework evidence**, a check fails or produces no useful result. What is the strongest note?

- A. “Failed.”
- B. “Not vulnerable.”
- C. “The tool is broken.”
- D. Record scope, time, command or request, relevant output, what the result does and does not establish, status (`Tried / no result` or `Untested`), and the next distinct action.

**Question 5 — integrated decision (challenge).**

A framework says a service is vulnerable while a manual check does not reproduce it. What should the report say?

- A. The framework is always right.
- B. Preserve both results, investigate conditions and check behavior, and do not claim confirmation until evidence supports it.
- C. Delete the manual result.
- D. Run the module against more hosts.

### Day 57

**Calendar:** [Day 57](04-90-day-calendar.md#day-57) · **Answer and examples:** [Day 57 key](06-quiz-answers.md#day-57).

**Question 1 — command choice (starter).** For **Establish domain and host context**, which is the best first, bounded action in the assigned practice lab?

- A. `nxc smb "$TARGET"`
- B. Run an automated exploit against every discovered host.
- C. Expand the command to the entire adjacent subnet.
- D. Skip recording scope and output until a result appears.

**Question 2 — evidence interpretation.** During **Establish domain and host context**, a tool returns a result consistent with the current hypothesis, but it has not been independently confirmed. What should you record?

- A. The vulnerability is confirmed because the tool reported it.
- B. The exact command, target, timestamp, relevant output, and a provisional interpretation; mark the claim unconfirmed.
- C. Only the most interesting line, without the command or target.
- D. A stronger impact claim so the report reads clearly.

**Question 3 — practical next step.** Your first check for **Establish domain and host context** gives an ambiguous or negative result. Which response best advances the assessment?

- A. Repeat the same command unchanged until it succeeds.
- B. Try the same lead against unrelated hosts.
- C. Check the assumptions and inputs, make one evidence-led adjustment, record the result, then move to another observed lead if uncertainty remains.
- D. Mark the attack path impossible without noting what was tested.

**Question 4 — troubleshooting and reporting.** While practicing **Establish domain and host context**, a check fails or produces no useful result. What is the strongest note?

- A. “Failed.”
- B. “Not vulnerable.”
- C. “The tool is broken.”
- D. Record scope, time, command or request, relevant output, what the result does and does not establish, status (`Tried / no result` or `Untested`), and the next distinct action.

**Question 5 — integrated decision (challenge).**

The supplied AD credentials work against a client, but DNS points to two servers claiming DC roles. What should you do first?

- A. Assume both are domain controllers and run all tools against both.
- B. Confirm roles and services from supplied information and narrow DNS/LDAP evidence, then work one assigned host at a time.
- C. Scan the surrounding subnet.
- D. Use whichever IP responds first.

### Day 58

**Calendar:** [Day 58](04-90-day-calendar.md#day-58) · **Answer and examples:** [Day 58 key](06-quiz-answers.md#day-58).

**Question 1 — command choice (starter).** For **LDAP and RootDSE**, which is the best first, bounded action in the assigned practice lab?

- A. `ldapsearch -x -H "ldap://$DC" -s base -b "" defaultNamingContext dnsHostName`
- B. Run an automated exploit against every discovered host.
- C. Expand the command to the entire adjacent subnet.
- D. Skip recording scope and output until a result appears.

**Question 2 — evidence interpretation.** During **LDAP and RootDSE**, a tool returns a result consistent with the current hypothesis, but it has not been independently confirmed. What should you record?

- A. The vulnerability is confirmed because the tool reported it.
- B. The exact command, target, timestamp, relevant output, and a provisional interpretation; mark the claim unconfirmed.
- C. Only the most interesting line, without the command or target.
- D. A stronger impact claim so the report reads clearly.

**Question 3 — practical next step.** Your first check for **LDAP and RootDSE** gives an ambiguous or negative result. Which response best advances the assessment?

- A. Repeat the same command unchanged until it succeeds.
- B. Try the same lead against unrelated hosts.
- C. Check the assumptions and inputs, make one evidence-led adjustment, record the result, then move to another observed lead if uncertainty remains.
- D. Mark the attack path impossible without noting what was tested.

**Question 4 — troubleshooting and reporting.** While practicing **LDAP and RootDSE**, a check fails or produces no useful result. What is the strongest note?

- A. “Failed.”
- B. “Not vulnerable.”
- C. “The tool is broken.”
- D. Record scope, time, command or request, relevant output, what the result does and does not establish, status (`Tried / no result` or `Untested`), and the next distinct action.

**Question 5 — integrated decision (challenge).**

RootDSE returns `defaultNamingContext`. Why is this useful?

- A. It proves the account is a domain admin.
- B. It supplies the directory naming context for targeted LDAP queries.
- C. It reveals all passwords.
- D. It means anonymous access can read every object.

### Day 59

**Calendar:** [Day 59](04-90-day-calendar.md#day-59) · **Answer and examples:** [Day 59 key](06-quiz-answers.md#day-59).

**Question 1 — command choice (starter).** For **SMB shares and access context**, which is the best first, bounded action in the assigned practice lab?

- A. `smbclient -N -L "//$TARGET"`
- B. Run an automated exploit against every discovered host.
- C. Expand the command to the entire adjacent subnet.
- D. Skip recording scope and output until a result appears.

**Question 2 — evidence interpretation.** During **SMB shares and access context**, a tool returns a result consistent with the current hypothesis, but it has not been independently confirmed. What should you record?

- A. The vulnerability is confirmed because the tool reported it.
- B. The exact command, target, timestamp, relevant output, and a provisional interpretation; mark the claim unconfirmed.
- C. Only the most interesting line, without the command or target.
- D. A stronger impact claim so the report reads clearly.

**Question 3 — practical next step.** Your first check for **SMB shares and access context** gives an ambiguous or negative result. Which response best advances the assessment?

- A. Repeat the same command unchanged until it succeeds.
- B. Try the same lead against unrelated hosts.
- C. Check the assumptions and inputs, make one evidence-led adjustment, record the result, then move to another observed lead if uncertainty remains.
- D. Mark the attack path impossible without noting what was tested.

**Question 4 — troubleshooting and reporting.** While practicing **SMB shares and access context**, a check fails or produces no useful result. What is the strongest note?

- A. “Failed.”
- B. “Not vulnerable.”
- C. “The tool is broken.”
- D. Record scope, time, command or request, relevant output, what the result does and does not establish, status (`Tried / no result` or `Untested`), and the next distinct action.

**Question 5 — integrated decision (challenge).**

An SMB share is listed but `ls` on the share is denied. What is proven?

- A. Files are readable.
- B. The share is advertised; the tested identity lacks listing access or another condition blocks it.
- C. The credential is invalid for all services.
- D. The share contains SYSVOL.

### Day 60

**Calendar:** [Day 60](04-90-day-calendar.md#day-60) · **Answer and examples:** [Day 60 key](06-quiz-answers.md#day-60).

**Question 1 — command choice (starter).** For **RPC, users, groups, and domain facts**, which is the best first, bounded action in the assigned practice lab?

- A. `rpcclient -N -U "" "$TARGET" -c querydominfo`
- B. Run an automated exploit against every discovered host.
- C. Expand the command to the entire adjacent subnet.
- D. Skip recording scope and output until a result appears.

**Question 2 — evidence interpretation.** During **RPC, users, groups, and domain facts**, a tool returns a result consistent with the current hypothesis, but it has not been independently confirmed. What should you record?

- A. The vulnerability is confirmed because the tool reported it.
- B. The exact command, target, timestamp, relevant output, and a provisional interpretation; mark the claim unconfirmed.
- C. Only the most interesting line, without the command or target.
- D. A stronger impact claim so the report reads clearly.

**Question 3 — practical next step.** Your first check for **RPC, users, groups, and domain facts** gives an ambiguous or negative result. Which response best advances the assessment?

- A. Repeat the same command unchanged until it succeeds.
- B. Try the same lead against unrelated hosts.
- C. Check the assumptions and inputs, make one evidence-led adjustment, record the result, then move to another observed lead if uncertainty remains.
- D. Mark the attack path impossible without noting what was tested.

**Question 4 — troubleshooting and reporting.** While practicing **RPC, users, groups, and domain facts**, a check fails or produces no useful result. What is the strongest note?

- A. “Failed.”
- B. “Not vulnerable.”
- C. “The tool is broken.”
- D. Record scope, time, command or request, relevant output, what the result does and does not establish, status (`Tried / no result` or `Untested`), and the next distinct action.

**Question 5 — integrated decision (challenge).**

`rpcclient enumdomusers` returns names. What is the correct next interpretation?

- A. Each name is a valid password candidate.
- B. The query exposed account names; record the source and use them only for an evidence-based next check.
- C. Each user can log in over SMB.
- D. Anonymous domain admin is confirmed.

## Days 61–90

### Day 61

**Calendar:** [Day 61](04-90-day-calendar.md#day-61) · **Answer and examples:** [Day 61 key](06-quiz-answers.md#day-61).

**Question 1 — command choice (starter).** For **Kerberos authentication and SPNs**, which is the best first, bounded action in the assigned practice lab?

- A. `impacket-GetUserSPNs -h`
- B. Run an automated exploit against every discovered host.
- C. Expand the command to the entire adjacent subnet.
- D. Skip recording scope and output until a result appears.

**Question 2 — evidence interpretation.** During **Kerberos authentication and SPNs**, a tool returns a result consistent with the current hypothesis, but it has not been independently confirmed. What should you record?

- A. The vulnerability is confirmed because the tool reported it.
- B. The exact command, target, timestamp, relevant output, and a provisional interpretation; mark the claim unconfirmed.
- C. Only the most interesting line, without the command or target.
- D. A stronger impact claim so the report reads clearly.

**Question 3 — practical next step.** Your first check for **Kerberos authentication and SPNs** gives an ambiguous or negative result. Which response best advances the assessment?

- A. Repeat the same command unchanged until it succeeds.
- B. Try the same lead against unrelated hosts.
- C. Check the assumptions and inputs, make one evidence-led adjustment, record the result, then move to another observed lead if uncertainty remains.
- D. Mark the attack path impossible without noting what was tested.

**Question 4 — troubleshooting and reporting.** While practicing **Kerberos authentication and SPNs**, a check fails or produces no useful result. What is the strongest note?

- A. “Failed.”
- B. “Not vulnerable.”
- C. “The tool is broken.”
- D. Record scope, time, command or request, relevant output, what the result does and does not establish, status (`Tried / no result` or `Untested`), and the next distinct action.

**Question 5 — integrated decision (challenge).**

Which statement distinguishes AS-REP roasting from Kerberoasting?

- A. AS-REP requests require a service principal; Kerberoasting does not.
- B. AS-REP checks accounts without preauthentication; Kerberoasting requests service tickets for SPN accounts, generally with domain credentials.
- C. Both are online password sprays.
- D. Both prove the recovered password works.

### Day 62

**Calendar:** [Day 62](04-90-day-calendar.md#day-62) · **Answer and examples:** [Day 62 key](06-quiz-answers.md#day-62).

**Question 1 — command choice (starter).** For **BloodHound data collection and graph reading**, which is the best first, bounded action in the assigned practice lab?

- A. `bloodhound-python -h`
- B. Run an automated exploit against every discovered host.
- C. Expand the command to the entire adjacent subnet.
- D. Skip recording scope and output until a result appears.

**Question 2 — evidence interpretation.** During **BloodHound data collection and graph reading**, a tool returns a result consistent with the current hypothesis, but it has not been independently confirmed. What should you record?

- A. The vulnerability is confirmed because the tool reported it.
- B. The exact command, target, timestamp, relevant output, and a provisional interpretation; mark the claim unconfirmed.
- C. Only the most interesting line, without the command or target.
- D. A stronger impact claim so the report reads clearly.

**Question 3 — practical next step.** Your first check for **BloodHound data collection and graph reading** gives an ambiguous or negative result. Which response best advances the assessment?

- A. Repeat the same command unchanged until it succeeds.
- B. Try the same lead against unrelated hosts.
- C. Check the assumptions and inputs, make one evidence-led adjustment, record the result, then move to another observed lead if uncertainty remains.
- D. Mark the attack path impossible without noting what was tested.

**Question 4 — troubleshooting and reporting.** While practicing **BloodHound data collection and graph reading**, a check fails or produces no useful result. What is the strongest note?

- A. “Failed.”
- B. “Not vulnerable.”
- C. “The tool is broken.”
- D. Record scope, time, command or request, relevant output, what the result does and does not establish, status (`Tried / no result` or `Untested`), and the next distinct action.

**Question 5 — integrated decision (challenge).**

BloodHound shows a path from a user to a high-privilege group. What is the strongest next step?

- A. Execute every edge in the graph automatically.
- B. Inspect the underlying relationship and object permissions, confirm identity/scope, and validate one edge at a time.
- C. Assume the graph is current and complete.
- D. Skip normal service enumeration.

### Day 63

**Calendar:** [Day 63](04-90-day-calendar.md#day-63) · **Answer and examples:** [Day 63 key](06-quiz-answers.md#day-63).

**Question 1 — command choice (starter).** For **AD review and identity-specific re-enumeration**, which is the best first, bounded action in the assigned practice lab?

- A. `nxc smb "$TARGET" -u "$USER" -p-`
- B. Run an automated exploit against every discovered host.
- C. Expand the command to the entire adjacent subnet.
- D. Skip recording scope and output until a result appears.

**Question 2 — evidence interpretation.** During **AD review and identity-specific re-enumeration**, a tool returns a result consistent with the current hypothesis, but it has not been independently confirmed. What should you record?

- A. The vulnerability is confirmed because the tool reported it.
- B. The exact command, target, timestamp, relevant output, and a provisional interpretation; mark the claim unconfirmed.
- C. Only the most interesting line, without the command or target.
- D. A stronger impact claim so the report reads clearly.

**Question 3 — practical next step.** Your first check for **AD review and identity-specific re-enumeration** gives an ambiguous or negative result. Which response best advances the assessment?

- A. Repeat the same command unchanged until it succeeds.
- B. Try the same lead against unrelated hosts.
- C. Check the assumptions and inputs, make one evidence-led adjustment, record the result, then move to another observed lead if uncertainty remains.
- D. Mark the attack path impossible without noting what was tested.

**Question 4 — troubleshooting and reporting.** While practicing **AD review and identity-specific re-enumeration**, a check fails or produces no useful result. What is the strongest note?

- A. “Failed.”
- B. “Not vulnerable.”
- C. “The tool is broken.”
- D. Record scope, time, command or request, relevant output, what the result does and does not establish, status (`Tried / no result` or `Untested`), and the next distinct action.

**Question 5 — integrated decision (challenge).**

A known domain credential reveals additional LDAP attributes. What belongs in the evidence note?

- A. Only “LDAP worked.”
- B. Account used, query/base/filter, time, relevant returned attributes, and difference from prior access.
- C. The plaintext password.
- D. Every directory object copied into Git.

### Day 64

**Calendar:** [Day 64](04-90-day-calendar.md#day-64) · **Answer and examples:** [Day 64 key](06-quiz-answers.md#day-64).

**Question 1 — command choice (starter).** For **Build an AD dependency graph**, which is the best first, bounded action in the assigned practice lab?

- A. `printf "%s -> %s: evidence, identity, result\n" "$SOURCE" "$DEST"`
- B. Run an automated exploit against every discovered host.
- C. Expand the command to the entire adjacent subnet.
- D. Skip recording scope and output until a result appears.

**Question 2 — evidence interpretation.** During **Build an AD dependency graph**, a tool returns a result consistent with the current hypothesis, but it has not been independently confirmed. What should you record?

- A. The vulnerability is confirmed because the tool reported it.
- B. The exact command, target, timestamp, relevant output, and a provisional interpretation; mark the claim unconfirmed.
- C. Only the most interesting line, without the command or target.
- D. A stronger impact claim so the report reads clearly.

**Question 3 — practical next step.** Your first check for **Build an AD dependency graph** gives an ambiguous or negative result. Which response best advances the assessment?

- A. Repeat the same command unchanged until it succeeds.
- B. Try the same lead against unrelated hosts.
- C. Check the assumptions and inputs, make one evidence-led adjustment, record the result, then move to another observed lead if uncertainty remains.
- D. Mark the attack path impossible without noting what was tested.

**Question 4 — troubleshooting and reporting.** While practicing **Build an AD dependency graph**, a check fails or produces no useful result. What is the strongest note?

- A. “Failed.”
- B. “Not vulnerable.”
- C. “The tool is broken.”
- D. Record scope, time, command or request, relevant output, what the result does and does not establish, status (`Tried / no result` or `Untested`), and the next distinct action.

**Question 5 — integrated decision (challenge).**

An AD graph has a path across three hosts, but one edge is based on stale collected data. What is the correct response?

- A. Trust the path because it is shortest.
- B. Refresh or manually validate the relevant relationship before using it as an attack hypothesis.
- C. Run a remote command on all three hosts.
- D. Ignore all graph data.

### Day 65

**Calendar:** [Day 65](04-90-day-calendar.md#day-65) · **Answer and examples:** [Day 65 key](06-quiz-answers.md#day-65).

**Question 1 — command choice (starter).** For **Recheck one known credential on one host**, which is the best first, bounded action in the assigned practice lab?

- A. `nxc smb "$TARGET" -u "$USER" -p "$PASSWORD"`
- B. Run an automated exploit against every discovered host.
- C. Expand the command to the entire adjacent subnet.
- D. Skip recording scope and output until a result appears.

**Question 2 — evidence interpretation.** During **Recheck one known credential on one host**, a tool returns a result consistent with the current hypothesis, but it has not been independently confirmed. What should you record?

- A. The vulnerability is confirmed because the tool reported it.
- B. The exact command, target, timestamp, relevant output, and a provisional interpretation; mark the claim unconfirmed.
- C. Only the most interesting line, without the command or target.
- D. A stronger impact claim so the report reads clearly.

**Question 3 — practical next step.** Your first check for **Recheck one known credential on one host** gives an ambiguous or negative result. Which response best advances the assessment?

- A. Repeat the same command unchanged until it succeeds.
- B. Try the same lead against unrelated hosts.
- C. Check the assumptions and inputs, make one evidence-led adjustment, record the result, then move to another observed lead if uncertainty remains.
- D. Mark the attack path impossible without noting what was tested.

**Question 4 — troubleshooting and reporting.** While practicing **Recheck one known credential on one host**, a check fails or produces no useful result. What is the strongest note?

- A. “Failed.”
- B. “Not vulnerable.”
- C. “The tool is broken.”
- D. Record scope, time, command or request, relevant output, what the result does and does not establish, status (`Tried / no result` or `Untested`), and the next distinct action.

**Question 5 — integrated decision (challenge).**

One password works for SMB on client A. What does that imply for client B?

- A. It is valid on all domain hosts.
- B. It is a credential lead; test only one evidence-supported, in-scope service/host and record the result.
- C. It proves administrator access.
- D. It should be added to every login list.

### Day 66

**Calendar:** [Day 66](04-90-day-calendar.md#day-66) · **Answer and examples:** [Day 66 key](06-quiz-answers.md#day-66).

**Question 1 — command choice (starter).** For **WinRM, WMI, and remote-session conditions**, which is the best first, bounded action in the assigned practice lab?

- A. `evil-winrm -h`
- B. Run an automated exploit against every discovered host.
- C. Expand the command to the entire adjacent subnet.
- D. Skip recording scope and output until a result appears.

**Question 2 — evidence interpretation.** During **WinRM, WMI, and remote-session conditions**, a tool returns a result consistent with the current hypothesis, but it has not been independently confirmed. What should you record?

- A. The vulnerability is confirmed because the tool reported it.
- B. The exact command, target, timestamp, relevant output, and a provisional interpretation; mark the claim unconfirmed.
- C. Only the most interesting line, without the command or target.
- D. A stronger impact claim so the report reads clearly.

**Question 3 — practical next step.** Your first check for **WinRM, WMI, and remote-session conditions** gives an ambiguous or negative result. Which response best advances the assessment?

- A. Repeat the same command unchanged until it succeeds.
- B. Try the same lead against unrelated hosts.
- C. Check the assumptions and inputs, make one evidence-led adjustment, record the result, then move to another observed lead if uncertainty remains.
- D. Mark the attack path impossible without noting what was tested.

**Question 4 — troubleshooting and reporting.** While practicing **WinRM, WMI, and remote-session conditions**, a check fails or produces no useful result. What is the strongest note?

- A. “Failed.”
- B. “Not vulnerable.”
- C. “The tool is broken.”
- D. Record scope, time, command or request, relevant output, what the result does and does not establish, status (`Tried / no result` or `Untested`), and the next distinct action.

**Question 5 — integrated decision (challenge).**

WinRM authentication succeeds. What must you establish before a lateral-movement claim?

- A. The remote identity, hostname/domain, shell type, and actual privileges.
- B. That port 5985 was open.
- C. That the password matches a domain account.
- D. That a command prompt appeared locally.

### Day 67

**Calendar:** [Day 67](04-90-day-calendar.md#day-67) · **Answer and examples:** [Day 67 key](06-quiz-answers.md#day-67).

**Question 1 — command choice (starter).** For **Lateral movement with an evidence-backed path**, which is the best first, bounded action in the assigned practice lab?

- A. `nxc smb "$TARGET" -u "$USER" -p "$PASSWORD"`
- B. Run an automated exploit against every discovered host.
- C. Expand the command to the entire adjacent subnet.
- D. Skip recording scope and output until a result appears.

**Question 2 — evidence interpretation.** During **Lateral movement with an evidence-backed path**, a tool returns a result consistent with the current hypothesis, but it has not been independently confirmed. What should you record?

- A. The vulnerability is confirmed because the tool reported it.
- B. The exact command, target, timestamp, relevant output, and a provisional interpretation; mark the claim unconfirmed.
- C. Only the most interesting line, without the command or target.
- D. A stronger impact claim so the report reads clearly.

**Question 3 — practical next step.** Your first check for **Lateral movement with an evidence-backed path** gives an ambiguous or negative result. Which response best advances the assessment?

- A. Repeat the same command unchanged until it succeeds.
- B. Try the same lead against unrelated hosts.
- C. Check the assumptions and inputs, make one evidence-led adjustment, record the result, then move to another observed lead if uncertainty remains.
- D. Mark the attack path impossible without noting what was tested.

**Question 4 — troubleshooting and reporting.** While practicing **Lateral movement with an evidence-backed path**, a check fails or produces no useful result. What is the strongest note?

- A. “Failed.”
- B. “Not vulnerable.”
- C. “The tool is broken.”
- D. Record scope, time, command or request, relevant output, what the result does and does not establish, status (`Tried / no result` or `Untested`), and the next distinct action.

**Question 5 — integrated decision (challenge).**

A user can authenticate to a host, but the remote-execution attempt is denied. What is the best report status?

- A. Host compromised.
- B. Authentication confirmed; remote execution denied for the tested method. Record the method and continue with another evidence-backed lead.
- C. Credential invalid everywhere.
- D. Lateral movement confirmed because SMB was open.

### Day 68

**Calendar:** [Day 68](04-90-day-calendar.md#day-68) · **Answer and examples:** [Day 68 key](06-quiz-answers.md#day-68).

**Question 1 — command choice (starter).** For **Re-enumerate after access changes**, which is the best first, bounded action in the assigned practice lab?

- A. `whoami /all & hostname`
- B. Run an automated exploit against every discovered host.
- C. Expand the command to the entire adjacent subnet.
- D. Skip recording scope and output until a result appears.

**Question 2 — evidence interpretation.** During **Re-enumerate after access changes**, a tool returns a result consistent with the current hypothesis, but it has not been independently confirmed. What should you record?

- A. The vulnerability is confirmed because the tool reported it.
- B. The exact command, target, timestamp, relevant output, and a provisional interpretation; mark the claim unconfirmed.
- C. Only the most interesting line, without the command or target.
- D. A stronger impact claim so the report reads clearly.

**Question 3 — practical next step.** Your first check for **Re-enumerate after access changes** gives an ambiguous or negative result. Which response best advances the assessment?

- A. Repeat the same command unchanged until it succeeds.
- B. Try the same lead against unrelated hosts.
- C. Check the assumptions and inputs, make one evidence-led adjustment, record the result, then move to another observed lead if uncertainty remains.
- D. Mark the attack path impossible without noting what was tested.

**Question 4 — troubleshooting and reporting.** While practicing **Re-enumerate after access changes**, a check fails or produces no useful result. What is the strongest note?

- A. “Failed.”
- B. “Not vulnerable.”
- C. “The tool is broken.”
- D. Record scope, time, command or request, relevant output, what the result does and does not establish, status (`Tried / no result` or `Untested`), and the next distinct action.

**Question 5 — integrated decision (challenge).**

Why enumerate again after a lateral movement step?

- A. The new identity/host may expose different local privileges, shares, sessions, and domain relationships.
- B. The first enumeration was necessarily wrong.
- C. Re-enumeration automatically grants privilege.
- D. It is required only after root access.

### Day 69

**Calendar:** [Day 69](04-90-day-calendar.md#day-69) · **Answer and examples:** [Day 69 key](06-quiz-answers.md#day-69).

**Question 1 — command choice (starter).** For **Domain-controller path and proof**, which is the best first, bounded action in the assigned practice lab?

- A. `Get-ADDomainController -Filter *`
- B. Run an automated exploit against every discovered host.
- C. Expand the command to the entire adjacent subnet.
- D. Skip recording scope and output until a result appears.

**Question 2 — evidence interpretation.** During **Domain-controller path and proof**, a tool returns a result consistent with the current hypothesis, but it has not been independently confirmed. What should you record?

- A. The vulnerability is confirmed because the tool reported it.
- B. The exact command, target, timestamp, relevant output, and a provisional interpretation; mark the claim unconfirmed.
- C. Only the most interesting line, without the command or target.
- D. A stronger impact claim so the report reads clearly.

**Question 3 — practical next step.** Your first check for **Domain-controller path and proof** gives an ambiguous or negative result. Which response best advances the assessment?

- A. Repeat the same command unchanged until it succeeds.
- B. Try the same lead against unrelated hosts.
- C. Check the assumptions and inputs, make one evidence-led adjustment, record the result, then move to another observed lead if uncertainty remains.
- D. Mark the attack path impossible without noting what was tested.

**Question 4 — troubleshooting and reporting.** While practicing **Domain-controller path and proof**, a check fails or produces no useful result. What is the strongest note?

- A. “Failed.”
- B. “Not vulnerable.”
- C. “The tool is broken.”
- D. Record scope, time, command or request, relevant output, what the result does and does not establish, status (`Tried / no result` or `Untested`), and the next distinct action.

**Question 5 — integrated decision (challenge).**

You have local administrator on an AD client but no DC access. Which statement is accurate?

- A. The domain is fully compromised.
- B. Client control is confirmed; the DC path and domain objectives remain separate and need their own evidence.
- C. The client's local Administrator password must work on the DC.
- D. A domain controller proof can be inferred.

### Day 70

**Calendar:** [Day 70](04-90-day-calendar.md#day-70) · **Answer and examples:** [Day 70 key](06-quiz-answers.md#day-70).

**Question 1 — command choice (starter).** For **AD cleanup and weekly report**, which is the best first, bounded action in the assigned practice lab?

- A. `ipconfig /all & whoami /all`
- B. Run an automated exploit against every discovered host.
- C. Expand the command to the entire adjacent subnet.
- D. Skip recording scope and output until a result appears.

**Question 2 — evidence interpretation.** During **AD cleanup and weekly report**, a tool returns a result consistent with the current hypothesis, but it has not been independently confirmed. What should you record?

- A. The vulnerability is confirmed because the tool reported it.
- B. The exact command, target, timestamp, relevant output, and a provisional interpretation; mark the claim unconfirmed.
- C. Only the most interesting line, without the command or target.
- D. A stronger impact claim so the report reads clearly.

**Question 3 — practical next step.** Your first check for **AD cleanup and weekly report** gives an ambiguous or negative result. Which response best advances the assessment?

- A. Repeat the same command unchanged until it succeeds.
- B. Try the same lead against unrelated hosts.
- C. Check the assumptions and inputs, make one evidence-led adjustment, record the result, then move to another observed lead if uncertainty remains.
- D. Mark the attack path impossible without noting what was tested.

**Question 4 — troubleshooting and reporting.** While practicing **AD cleanup and weekly report**, a check fails or produces no useful result. What is the strongest note?

- A. “Failed.”
- B. “Not vulnerable.”
- C. “The tool is broken.”
- D. Record scope, time, command or request, relevant output, what the result does and does not establish, status (`Tried / no result` or `Untested`), and the next distinct action.

**Question 5 — integrated decision (challenge).**

Which AD transition note is most useful to a reviewer?

- A. “Moved laterally with credentials.”
- B. Source host/account, evidence for the credential or permission, destination/service, exact action/result, new identity, and proof path.
- C. A graph screenshot without labels.
- D. A copied password list.

### Day 71

**Calendar:** [Day 71](04-90-day-calendar.md#day-71) · **Answer and examples:** [Day 71 key](06-quiz-answers.md#day-71).

**Question 1 — command choice (starter).** For **Full assessment setup and target board**, which is the best first, bounded action in the assigned practice lab?

- A. `date -Is; timedatectl status`
- B. Run an automated exploit against every discovered host.
- C. Expand the command to the entire adjacent subnet.
- D. Skip recording scope and output until a result appears.

**Question 2 — evidence interpretation.** During **Full assessment setup and target board**, a tool returns a result consistent with the current hypothesis, but it has not been independently confirmed. What should you record?

- A. The vulnerability is confirmed because the tool reported it.
- B. The exact command, target, timestamp, relevant output, and a provisional interpretation; mark the claim unconfirmed.
- C. Only the most interesting line, without the command or target.
- D. A stronger impact claim so the report reads clearly.

**Question 3 — practical next step.** Your first check for **Full assessment setup and target board** gives an ambiguous or negative result. Which response best advances the assessment?

- A. Repeat the same command unchanged until it succeeds.
- B. Try the same lead against unrelated hosts.
- C. Check the assumptions and inputs, make one evidence-led adjustment, record the result, then move to another observed lead if uncertainty remains.
- D. Mark the attack path impossible without noting what was tested.

**Question 4 — troubleshooting and reporting.** While practicing **Full assessment setup and target board**, a check fails or produces no useful result. What is the strongest note?

- A. “Failed.”
- B. “Not vulnerable.”
- C. “The tool is broken.”
- D. Record scope, time, command or request, relevant output, what the result does and does not establish, status (`Tried / no result` or `Untested`), and the next distinct action.

**Question 5 — integrated decision (challenge).**

Before beginning a timed challenge, what is the best setup sequence?

- A. Start scans, then discover the objective and create notes later.
- B. Read scope/objectives, create private workspace and logs, confirm time, then begin scoped recon.
- C. Open the walkthrough in another tab.
- D. Run the broadest scan first.

### Day 72

**Calendar:** [Day 72](04-90-day-calendar.md#day-72) · **Answer and examples:** [Day 72 key](06-quiz-answers.md#day-72).

**Question 1 — command choice (starter).** For **Initial scan and service follow-up**, which is the best first, bounded action in the assigned practice lab?

- A. `nmap -Pn -n --top-ports 1000 --reason -oA "$HOSTDIR/top1000" "$TARGET"`
- B. Run an automated exploit against every discovered host.
- C. Expand the command to the entire adjacent subnet.
- D. Skip recording scope and output until a result appears.

**Question 2 — evidence interpretation.** During **Initial scan and service follow-up**, a tool returns a result consistent with the current hypothesis, but it has not been independently confirmed. What should you record?

- A. The vulnerability is confirmed because the tool reported it.
- B. The exact command, target, timestamp, relevant output, and a provisional interpretation; mark the claim unconfirmed.
- C. Only the most interesting line, without the command or target.
- D. A stronger impact claim so the report reads clearly.

**Question 3 — practical next step.** Your first check for **Initial scan and service follow-up** gives an ambiguous or negative result. Which response best advances the assessment?

- A. Repeat the same command unchanged until it succeeds.
- B. Try the same lead against unrelated hosts.
- C. Check the assumptions and inputs, make one evidence-led adjustment, record the result, then move to another observed lead if uncertainty remains.
- D. Mark the attack path impossible without noting what was tested.

**Question 4 — troubleshooting and reporting.** While practicing **Initial scan and service follow-up**, a check fails or produces no useful result. What is the strongest note?

- A. “Failed.”
- B. “Not vulnerable.”
- C. “The tool is broken.”
- D. Record scope, time, command or request, relevant output, what the result does and does not establish, status (`Tried / no result` or `Untested`), and the next distinct action.

**Question 5 — integrated decision (challenge).**

A long service scan is running. OffSec recommends what kind of follow-up while it runs?

- A. Launch heavy scans against every target.
- B. Manually inspect observed services and keep activity scoped while the longer scan completes.
- C. Stop all note-taking until it finishes.
- D. Assume ports not in the quick scan are closed.

### Day 73

**Calendar:** [Day 73](04-90-day-calendar.md#day-73) · **Answer and examples:** [Day 73 key](06-quiz-answers.md#day-73).

**Question 1 — command choice (starter).** For **Hypothesis, validation, and parking rule**, which is the best first, bounded action in the assigned practice lab?

- A. `printf "Observed: ...\nHypothesis: ...\nNext test: ...\n"`
- B. Run an automated exploit against every discovered host.
- C. Expand the command to the entire adjacent subnet.
- D. Skip recording scope and output until a result appears.

**Question 2 — evidence interpretation.** During **Hypothesis, validation, and parking rule**, a tool returns a result consistent with the current hypothesis, but it has not been independently confirmed. What should you record?

- A. The vulnerability is confirmed because the tool reported it.
- B. The exact command, target, timestamp, relevant output, and a provisional interpretation; mark the claim unconfirmed.
- C. Only the most interesting line, without the command or target.
- D. A stronger impact claim so the report reads clearly.

**Question 3 — practical next step.** Your first check for **Hypothesis, validation, and parking rule** gives an ambiguous or negative result. Which response best advances the assessment?

- A. Repeat the same command unchanged until it succeeds.
- B. Try the same lead against unrelated hosts.
- C. Check the assumptions and inputs, make one evidence-led adjustment, record the result, then move to another observed lead if uncertainty remains.
- D. Mark the attack path impossible without noting what was tested.

**Question 4 — troubleshooting and reporting.** While practicing **Hypothesis, validation, and parking rule**, a check fails or produces no useful result. What is the strongest note?

- A. “Failed.”
- B. “Not vulnerable.”
- C. “The tool is broken.”
- D. Record scope, time, command or request, relevant output, what the result does and does not establish, status (`Tried / no result` or `Untested`), and the next distinct action.

**Question 5 — integrated decision (challenge).**

You spent the full timebox on one exploit with no new evidence. What should happen?

- A. Repeat it with random payload changes.
- B. Record the result and missing precondition, park it, and move to a different evidence-backed lead or target.
- C. Expand the target range.
- D. Remove it from the notes.

### Day 74

**Calendar:** [Day 74](04-90-day-calendar.md#day-74) · **Answer and examples:** [Day 74 key](06-quiz-answers.md#day-74).

**Question 1 — command choice (starter).** For **Initial access and local enumeration**, which is the best first, bounded action in the assigned practice lab?

- A. `id; hostname; pwd`
- B. Run an automated exploit against every discovered host.
- C. Expand the command to the entire adjacent subnet.
- D. Skip recording scope and output until a result appears.

**Question 2 — evidence interpretation.** During **Initial access and local enumeration**, a tool returns a result consistent with the current hypothesis, but it has not been independently confirmed. What should you record?

- A. The vulnerability is confirmed because the tool reported it.
- B. The exact command, target, timestamp, relevant output, and a provisional interpretation; mark the claim unconfirmed.
- C. Only the most interesting line, without the command or target.
- D. A stronger impact claim so the report reads clearly.

**Question 3 — practical next step.** Your first check for **Initial access and local enumeration** gives an ambiguous or negative result. Which response best advances the assessment?

- A. Repeat the same command unchanged until it succeeds.
- B. Try the same lead against unrelated hosts.
- C. Check the assumptions and inputs, make one evidence-led adjustment, record the result, then move to another observed lead if uncertainty remains.
- D. Mark the attack path impossible without noting what was tested.

**Question 4 — troubleshooting and reporting.** While practicing **Initial access and local enumeration**, a check fails or produces no useful result. What is the strongest note?

- A. “Failed.”
- B. “Not vulnerable.”
- C. “The tool is broken.”
- D. Record scope, time, command or request, relevant output, what the result does and does not establish, status (`Tried / no result` or `Untested`), and the next distinct action.

**Question 5 — integrated decision (challenge).**

After initial access, which is the correct workflow?

- A. Run a privilege exploit immediately.
- B. Record identity/host/time/network context, then perform local enumeration and form a hypothesis.
- C. Start password spraying.
- D. Assume the shell is administrator.

### Day 75

**Calendar:** [Day 75](04-90-day-calendar.md#day-75) · **Answer and examples:** [Day 75 key](06-quiz-answers.md#day-75).

**Question 1 — command choice (starter).** For **Revisit and prove the escalation path**, which is the best first, bounded action in the assigned practice lab?

- A. `sudo -l; id`
- B. Run an automated exploit against every discovered host.
- C. Expand the command to the entire adjacent subnet.
- D. Skip recording scope and output until a result appears.

**Question 2 — evidence interpretation.** During **Revisit and prove the escalation path**, a tool returns a result consistent with the current hypothesis, but it has not been independently confirmed. What should you record?

- A. The vulnerability is confirmed because the tool reported it.
- B. The exact command, target, timestamp, relevant output, and a provisional interpretation; mark the claim unconfirmed.
- C. Only the most interesting line, without the command or target.
- D. A stronger impact claim so the report reads clearly.

**Question 3 — practical next step.** Your first check for **Revisit and prove the escalation path** gives an ambiguous or negative result. Which response best advances the assessment?

- A. Repeat the same command unchanged until it succeeds.
- B. Try the same lead against unrelated hosts.
- C. Check the assumptions and inputs, make one evidence-led adjustment, record the result, then move to another observed lead if uncertainty remains.
- D. Mark the attack path impossible without noting what was tested.

**Question 4 — troubleshooting and reporting.** While practicing **Revisit and prove the escalation path**, a check fails or produces no useful result. What is the strongest note?

- A. “Failed.”
- B. “Not vulnerable.”
- C. “The tool is broken.”
- D. Record scope, time, command or request, relevant output, what the result does and does not establish, status (`Tried / no result` or `Untested`), and the next distinct action.

**Question 5 — integrated decision (challenge).**

An escalation command returns success, but `id`/`whoami` still shows the original user. What should you claim?

- A. Privilege escalation succeeded.
- B. The command returned success but elevated identity is not confirmed; investigate output and verify the intended permission.
- C. Root proof is implied.
- D. The target is unstable, so stop documenting.

### Day 76

**Calendar:** [Day 76](04-90-day-calendar.md#day-76) · **Answer and examples:** [Day 76 key](06-quiz-answers.md#day-76).

**Question 1 — command choice (starter).** For **Report while evidence is fresh**, which is the best first, bounded action in the assigned practice lab?

- A. `date -Is; find "$HOSTDIR" -type f -printf "%TY-%Tm-%TdT%TH:%TM %p\n"`
- B. Run an automated exploit against every discovered host.
- C. Expand the command to the entire adjacent subnet.
- D. Skip recording scope and output until a result appears.

**Question 2 — evidence interpretation.** During **Report while evidence is fresh**, a tool returns a result consistent with the current hypothesis, but it has not been independently confirmed. What should you record?

- A. The vulnerability is confirmed because the tool reported it.
- B. The exact command, target, timestamp, relevant output, and a provisional interpretation; mark the claim unconfirmed.
- C. Only the most interesting line, without the command or target.
- D. A stronger impact claim so the report reads clearly.

**Question 3 — practical next step.** Your first check for **Report while evidence is fresh** gives an ambiguous or negative result. Which response best advances the assessment?

- A. Repeat the same command unchanged until it succeeds.
- B. Try the same lead against unrelated hosts.
- C. Check the assumptions and inputs, make one evidence-led adjustment, record the result, then move to another observed lead if uncertainty remains.
- D. Mark the attack path impossible without noting what was tested.

**Question 4 — troubleshooting and reporting.** While practicing **Report while evidence is fresh**, a check fails or produces no useful result. What is the strongest note?

- A. “Failed.”
- B. “Not vulnerable.”
- C. “The tool is broken.”
- D. Record scope, time, command or request, relevant output, what the result does and does not establish, status (`Tried / no result` or `Untested`), and the next distinct action.

**Question 5 — integrated decision (challenge).**

Which reporting habit most directly reduces rework?

- A. Write the entire report from memory after the challenge.
- B. Record commands, relevant output, timestamps, and evidence references while working.
- C. Save only screenshots.
- D. Keep only successful commands.

### Day 77

**Calendar:** [Day 77](04-90-day-calendar.md#day-77) · **Answer and examples:** [Day 77 key](06-quiz-answers.md#day-77).

**Question 1 — command choice (starter).** For **Unhinted retest and gap review**, which is the best first, bounded action in the assigned practice lab?

- A. `git diff --check`
- B. Run an automated exploit against every discovered host.
- C. Expand the command to the entire adjacent subnet.
- D. Skip recording scope and output until a result appears.

**Question 2 — evidence interpretation.** During **Unhinted retest and gap review**, a tool returns a result consistent with the current hypothesis, but it has not been independently confirmed. What should you record?

- A. The vulnerability is confirmed because the tool reported it.
- B. The exact command, target, timestamp, relevant output, and a provisional interpretation; mark the claim unconfirmed.
- C. Only the most interesting line, without the command or target.
- D. A stronger impact claim so the report reads clearly.

**Question 3 — practical next step.** Your first check for **Unhinted retest and gap review** gives an ambiguous or negative result. Which response best advances the assessment?

- A. Repeat the same command unchanged until it succeeds.
- B. Try the same lead against unrelated hosts.
- C. Check the assumptions and inputs, make one evidence-led adjustment, record the result, then move to another observed lead if uncertainty remains.
- D. Mark the attack path impossible without noting what was tested.

**Question 4 — troubleshooting and reporting.** While practicing **Unhinted retest and gap review**, a check fails or produces no useful result. What is the strongest note?

- A. “Failed.”
- B. “Not vulnerable.”
- C. “The tool is broken.”
- D. Record scope, time, command or request, relevant output, what the result does and does not establish, status (`Tried / no result` or `Untested`), and the next distinct action.

**Question 5 — integrated decision (challenge).**

You can finish a machine only while following a walkthrough. What does that say about readiness?

- A. The skill is demonstrated.
- B. The result is assisted, not yet demonstrated unaided; reset and repeat without hints.
- C. Notes are unnecessary.
- D. The exam will contain the same machine.

### Day 78

**Calendar:** [Day 78](04-90-day-calendar.md#day-78) · **Answer and examples:** [Day 78 key](06-quiz-answers.md#day-78).

**Question 1 — command choice (starter).** For **Mock preparation and policy check**, which is the best first, bounded action in the assigned practice lab?

- A. `python3 study/scripts/progress.py report`
- B. Run an automated exploit against every discovered host.
- C. Expand the command to the entire adjacent subnet.
- D. Skip recording scope and output until a result appears.

**Question 2 — evidence interpretation.** During **Mock preparation and policy check**, a tool returns a result consistent with the current hypothesis, but it has not been independently confirmed. What should you record?

- A. The vulnerability is confirmed because the tool reported it.
- B. The exact command, target, timestamp, relevant output, and a provisional interpretation; mark the claim unconfirmed.
- C. Only the most interesting line, without the command or target.
- D. A stronger impact claim so the report reads clearly.

**Question 3 — practical next step.** Your first check for **Mock preparation and policy check** gives an ambiguous or negative result. Which response best advances the assessment?

- A. Repeat the same command unchanged until it succeeds.
- B. Try the same lead against unrelated hosts.
- C. Check the assumptions and inputs, make one evidence-led adjustment, record the result, then move to another observed lead if uncertainty remains.
- D. Mark the attack path impossible without noting what was tested.

**Question 4 — troubleshooting and reporting.** While practicing **Mock preparation and policy check**, a check fails or produces no useful result. What is the strongest note?

- A. “Failed.”
- B. “Not vulnerable.”
- C. “The tool is broken.”
- D. Record scope, time, command or request, relevant output, what the result does and does not establish, status (`Tried / no result` or `Untested`), and the next distinct action.

**Question 5 — integrated decision (challenge).**

Which preparation item should be finalized before a timed mock?

- A. A walkthrough for each target.
- B. Scope/rules, workspace, clock, logger, report scaffold, and a plan to avoid hints.
- C. New tools installed during the mock.
- D. A password list for every service.

### Day 79

**Calendar:** [Day 79](04-90-day-calendar.md#day-79) · **Answer and examples:** [Day 79 key](06-quiz-answers.md#day-79).

**Question 1 — command choice (starter).** For **Timed challenge: plan and initial recon**, which is the best first, bounded action in the assigned practice lab?

- A. `nmap -Pn -n --top-ports 1000 --reason -oA "$HOSTDIR/recon" "$TARGET"`
- B. Run an automated exploit against every discovered host.
- C. Expand the command to the entire adjacent subnet.
- D. Skip recording scope and output until a result appears.

**Question 2 — evidence interpretation.** During **Timed challenge: plan and initial recon**, a tool returns a result consistent with the current hypothesis, but it has not been independently confirmed. What should you record?

- A. The vulnerability is confirmed because the tool reported it.
- B. The exact command, target, timestamp, relevant output, and a provisional interpretation; mark the claim unconfirmed.
- C. Only the most interesting line, without the command or target.
- D. A stronger impact claim so the report reads clearly.

**Question 3 — practical next step.** Your first check for **Timed challenge: plan and initial recon** gives an ambiguous or negative result. Which response best advances the assessment?

- A. Repeat the same command unchanged until it succeeds.
- B. Try the same lead against unrelated hosts.
- C. Check the assumptions and inputs, make one evidence-led adjustment, record the result, then move to another observed lead if uncertainty remains.
- D. Mark the attack path impossible without noting what was tested.

**Question 4 — troubleshooting and reporting.** While practicing **Timed challenge: plan and initial recon**, a check fails or produces no useful result. What is the strongest note?

- A. “Failed.”
- B. “Not vulnerable.”
- C. “The tool is broken.”
- D. Record scope, time, command or request, relevant output, what the result does and does not establish, status (`Tried / no result` or `Untested`), and the next distinct action.

**Question 5 — integrated decision (challenge).**

A quick scan misses a service later found by a full scan. What is the correct interpretation?

- A. The quick scan proves the service was closed.
- B. The quick scan had limited coverage; record its scope and use the fuller result as new evidence.
- C. The service appeared only after exploitation.
- D. Nmap output should be discarded.

### Day 80

**Calendar:** [Day 80](04-90-day-calendar.md#day-80) · **Answer and examples:** [Day 80 key](06-quiz-answers.md#day-80).

**Question 1 — command choice (starter).** For **Timed challenge: enumeration and exploitation**, which is the best first, bounded action in the assigned practice lab?

- A. `nmap -Pn -n -sV -p "$PORTS" -oA "$HOSTDIR/services" "$TARGET"`
- B. Run an automated exploit against every discovered host.
- C. Expand the command to the entire adjacent subnet.
- D. Skip recording scope and output until a result appears.

**Question 2 — evidence interpretation.** During **Timed challenge: enumeration and exploitation**, a tool returns a result consistent with the current hypothesis, but it has not been independently confirmed. What should you record?

- A. The vulnerability is confirmed because the tool reported it.
- B. The exact command, target, timestamp, relevant output, and a provisional interpretation; mark the claim unconfirmed.
- C. Only the most interesting line, without the command or target.
- D. A stronger impact claim so the report reads clearly.

**Question 3 — practical next step.** Your first check for **Timed challenge: enumeration and exploitation** gives an ambiguous or negative result. Which response best advances the assessment?

- A. Repeat the same command unchanged until it succeeds.
- B. Try the same lead against unrelated hosts.
- C. Check the assumptions and inputs, make one evidence-led adjustment, record the result, then move to another observed lead if uncertainty remains.
- D. Mark the attack path impossible without noting what was tested.

**Question 4 — troubleshooting and reporting.** While practicing **Timed challenge: enumeration and exploitation**, a check fails or produces no useful result. What is the strongest note?

- A. “Failed.”
- B. “Not vulnerable.”
- C. “The tool is broken.”
- D. Record scope, time, command or request, relevant output, what the result does and does not establish, status (`Tried / no result` or `Untested`), and the next distinct action.

**Question 5 — integrated decision (challenge).**

You have an AD foothold but have not checked accessible shares or domain relationships under that identity. What is the best next action?

- A. Go directly to DC exploitation.
- B. Re-enumerate shares and relevant domain relationships as that identity, then follow evidence.
- C. Run a subnet-wide scan.
- D. Assume the user is low privilege and stop.

### Day 81

**Calendar:** [Day 81](04-90-day-calendar.md#day-81) · **Answer and examples:** [Day 81 key](06-quiz-answers.md#day-81).

**Question 1 — command choice (starter).** For **Timed challenge: local enumeration and privilege**, which is the best first, bounded action in the assigned practice lab?

- A. `whoami /all`
- B. Run an automated exploit against every discovered host.
- C. Expand the command to the entire adjacent subnet.
- D. Skip recording scope and output until a result appears.

**Question 2 — evidence interpretation.** During **Timed challenge: local enumeration and privilege**, a tool returns a result consistent with the current hypothesis, but it has not been independently confirmed. What should you record?

- A. The vulnerability is confirmed because the tool reported it.
- B. The exact command, target, timestamp, relevant output, and a provisional interpretation; mark the claim unconfirmed.
- C. Only the most interesting line, without the command or target.
- D. A stronger impact claim so the report reads clearly.

**Question 3 — practical next step.** Your first check for **Timed challenge: local enumeration and privilege** gives an ambiguous or negative result. Which response best advances the assessment?

- A. Repeat the same command unchanged until it succeeds.
- B. Try the same lead against unrelated hosts.
- C. Check the assumptions and inputs, make one evidence-led adjustment, record the result, then move to another observed lead if uncertainty remains.
- D. Mark the attack path impossible without noting what was tested.

**Question 4 — troubleshooting and reporting.** While practicing **Timed challenge: local enumeration and privilege**, a check fails or produces no useful result. What is the strongest note?

- A. “Failed.”
- B. “Not vulnerable.”
- C. “The tool is broken.”
- D. Record scope, time, command or request, relevant output, what the result does and does not establish, status (`Tried / no result` or `Untested`), and the next distinct action.

**Question 5 — integrated decision (challenge).**

What is the best reason to inspect local process and service context after a shell?

- A. It may reveal an evidence-backed escalation path such as a privileged service or writable dependency.
- B. It always identifies a kernel exploit.
- C. It proves the target is vulnerable.
- D. It replaces checking identity.

### Day 82

**Calendar:** [Day 82](04-90-day-calendar.md#day-82) · **Answer and examples:** [Day 82 key](06-quiz-answers.md#day-82).

**Question 1 — command choice (starter).** For **Timed challenge: AD transitions and proof**, which is the best first, bounded action in the assigned practice lab?

- A. `ipconfig /all & whoami /all`
- B. Run an automated exploit against every discovered host.
- C. Expand the command to the entire adjacent subnet.
- D. Skip recording scope and output until a result appears.

**Question 2 — evidence interpretation.** During **Timed challenge: AD transitions and proof**, a tool returns a result consistent with the current hypothesis, but it has not been independently confirmed. What should you record?

- A. The vulnerability is confirmed because the tool reported it.
- B. The exact command, target, timestamp, relevant output, and a provisional interpretation; mark the claim unconfirmed.
- C. Only the most interesting line, without the command or target.
- D. A stronger impact claim so the report reads clearly.

**Question 3 — practical next step.** Your first check for **Timed challenge: AD transitions and proof** gives an ambiguous or negative result. Which response best advances the assessment?

- A. Repeat the same command unchanged until it succeeds.
- B. Try the same lead against unrelated hosts.
- C. Check the assumptions and inputs, make one evidence-led adjustment, record the result, then move to another observed lead if uncertainty remains.
- D. Mark the attack path impossible without noting what was tested.

**Question 4 — troubleshooting and reporting.** While practicing **Timed challenge: AD transitions and proof**, a check fails or produces no useful result. What is the strongest note?

- A. “Failed.”
- B. “Not vulnerable.”
- C. “The tool is broken.”
- D. Record scope, time, command or request, relevant output, what the result does and does not establish, status (`Tried / no result` or `Untested`), and the next distinct action.

**Question 5 — integrated decision (challenge).**

A screenshot shows proof contents but not the target IP. Under the current guide, what is the issue?

- A. No issue if the value is visible.
- B. The required proof screenshot must also include target IP context; capture it according to the guide.
- C. Add the IP later using an image editor.
- D. Crop the screenshot to the proof file.

### Day 83

**Calendar:** [Day 83](04-90-day-calendar.md#day-83) · **Answer and examples:** [Day 83 key](06-quiz-answers.md#day-83).

**Question 1 — command choice (starter).** For **Finish the mock and stop at the time limit**, which is the best first, bounded action in the assigned practice lab?

- A. `date -Is; find "$HOSTDIR" -type f -printf "%TY-%Tm-%TdT%TH:%TM %p\n"`
- B. Run an automated exploit against every discovered host.
- C. Expand the command to the entire adjacent subnet.
- D. Skip recording scope and output until a result appears.

**Question 2 — evidence interpretation.** During **Finish the mock and stop at the time limit**, a tool returns a result consistent with the current hypothesis, but it has not been independently confirmed. What should you record?

- A. The vulnerability is confirmed because the tool reported it.
- B. The exact command, target, timestamp, relevant output, and a provisional interpretation; mark the claim unconfirmed.
- C. Only the most interesting line, without the command or target.
- D. A stronger impact claim so the report reads clearly.

**Question 3 — practical next step.** Your first check for **Finish the mock and stop at the time limit** gives an ambiguous or negative result. Which response best advances the assessment?

- A. Repeat the same command unchanged until it succeeds.
- B. Try the same lead against unrelated hosts.
- C. Check the assumptions and inputs, make one evidence-led adjustment, record the result, then move to another observed lead if uncertainty remains.
- D. Mark the attack path impossible without noting what was tested.

**Question 4 — troubleshooting and reporting.** While practicing **Finish the mock and stop at the time limit**, a check fails or produces no useful result. What is the strongest note?

- A. “Failed.”
- B. “Not vulnerable.”
- C. “The tool is broken.”
- D. Record scope, time, command or request, relevant output, what the result does and does not establish, status (`Tried / no result` or `Untested`), and the next distinct action.

**Question 5 — integrated decision (challenge).**

At the mock time limit, one lead is unresolved. What is the correct behavior?

- A. Continue until it works.
- B. Stop, record status and next hypothesis, and include it in the debrief.
- C. Delete the lead to improve the score.
- D. Use a walkthrough before the mock ends.

### Day 84

**Calendar:** [Day 84](04-90-day-calendar.md#day-84) · **Answer and examples:** [Day 84 key](06-quiz-answers.md#day-84).

**Question 1 — command choice (starter).** For **Report review and mock debrief**, which is the best first, bounded action in the assigned practice lab?

- A. `python3 playbook/scripts/validate_report.py --help`
- B. Run an automated exploit against every discovered host.
- C. Expand the command to the entire adjacent subnet.
- D. Skip recording scope and output until a result appears.

**Question 2 — evidence interpretation.** During **Report review and mock debrief**, a tool returns a result consistent with the current hypothesis, but it has not been independently confirmed. What should you record?

- A. The vulnerability is confirmed because the tool reported it.
- B. The exact command, target, timestamp, relevant output, and a provisional interpretation; mark the claim unconfirmed.
- C. Only the most interesting line, without the command or target.
- D. A stronger impact claim so the report reads clearly.

**Question 3 — practical next step.** Your first check for **Report review and mock debrief** gives an ambiguous or negative result. Which response best advances the assessment?

- A. Repeat the same command unchanged until it succeeds.
- B. Try the same lead against unrelated hosts.
- C. Check the assumptions and inputs, make one evidence-led adjustment, record the result, then move to another observed lead if uncertainty remains.
- D. Mark the attack path impossible without noting what was tested.

**Question 4 — troubleshooting and reporting.** While practicing **Report review and mock debrief**, a check fails or produces no useful result. What is the strongest note?

- A. “Failed.”
- B. “Not vulnerable.”
- C. “The tool is broken.”
- D. Record scope, time, command or request, relevant output, what the result does and does not establish, status (`Tried / no result` or `Untested`), and the next distinct action.

**Question 5 — integrated decision (challenge).**

Which is the best post-mock review order?

- A. Watch every walkthrough first, then guess what went wrong.
- B. Review your evidence/report, identify the exact gap, consult the course lesson, then use a relevant walkthrough only for that gap and retest unaided.
- C. Repeat the whole mock immediately without notes.
- D. Count only machines rooted.

### Day 85

**Calendar:** [Day 85](04-90-day-calendar.md#day-85) · **Answer and examples:** [Day 85 key](06-quiz-answers.md#day-85).

**Question 1 — command choice (starter).** For **Repair the largest practical gap**, which is the best first, bounded action in the assigned practice lab?

- A. `python3 study/scripts/progress.py report`
- B. Run an automated exploit against every discovered host.
- C. Expand the command to the entire adjacent subnet.
- D. Skip recording scope and output until a result appears.

**Question 2 — evidence interpretation.** During **Repair the largest practical gap**, a tool returns a result consistent with the current hypothesis, but it has not been independently confirmed. What should you record?

- A. The vulnerability is confirmed because the tool reported it.
- B. The exact command, target, timestamp, relevant output, and a provisional interpretation; mark the claim unconfirmed.
- C. Only the most interesting line, without the command or target.
- D. A stronger impact claim so the report reads clearly.

**Question 3 — practical next step.** Your first check for **Repair the largest practical gap** gives an ambiguous or negative result. Which response best advances the assessment?

- A. Repeat the same command unchanged until it succeeds.
- B. Try the same lead against unrelated hosts.
- C. Check the assumptions and inputs, make one evidence-led adjustment, record the result, then move to another observed lead if uncertainty remains.
- D. Mark the attack path impossible without noting what was tested.

**Question 4 — troubleshooting and reporting.** While practicing **Repair the largest practical gap**, a check fails or produces no useful result. What is the strongest note?

- A. “Failed.”
- B. “Not vulnerable.”
- C. “The tool is broken.”
- D. Record scope, time, command or request, relevant output, what the result does and does not establish, status (`Tried / no result` or `Untested`), and the next distinct action.

**Question 5 — integrated decision (challenge).**

Your weakest area is DNS enumeration. What is the strongest repair session?

- A. Read a list of DNS commands only.
- B. Revisit the course topic, complete a relevant lab exercise, save outputs, and explain what each response means.
- C. Watch a random AD video.
- D. Run every DNS script against a public domain.

### Day 86

**Calendar:** [Day 86](04-90-day-calendar.md#day-86) · **Answer and examples:** [Day 86 key](06-quiz-answers.md#day-86).

**Question 1 — command choice (starter).** For **Repair the next practical gap**, which is the best first, bounded action in the assigned practice lab?

- A. `python3 study/scripts/progress.py report`
- B. Run an automated exploit against every discovered host.
- C. Expand the command to the entire adjacent subnet.
- D. Skip recording scope and output until a result appears.

**Question 2 — evidence interpretation.** During **Repair the next practical gap**, a tool returns a result consistent with the current hypothesis, but it has not been independently confirmed. What should you record?

- A. The vulnerability is confirmed because the tool reported it.
- B. The exact command, target, timestamp, relevant output, and a provisional interpretation; mark the claim unconfirmed.
- C. Only the most interesting line, without the command or target.
- D. A stronger impact claim so the report reads clearly.

**Question 3 — practical next step.** Your first check for **Repair the next practical gap** gives an ambiguous or negative result. Which response best advances the assessment?

- A. Repeat the same command unchanged until it succeeds.
- B. Try the same lead against unrelated hosts.
- C. Check the assumptions and inputs, make one evidence-led adjustment, record the result, then move to another observed lead if uncertainty remains.
- D. Mark the attack path impossible without noting what was tested.

**Question 4 — troubleshooting and reporting.** While practicing **Repair the next practical gap**, a check fails or produces no useful result. What is the strongest note?

- A. “Failed.”
- B. “Not vulnerable.”
- C. “The tool is broken.”
- D. Record scope, time, command or request, relevant output, what the result does and does not establish, status (`Tried / no result` or `Untested`), and the next distinct action.

**Question 5 — integrated decision (challenge).**

Your notes list a command but not when to use it. What should the revision add?

- A. More flags without explanation.
- B. Preconditions/evidence, expected result, meaning, next step, and a failure/stopping condition.
- C. A copied walkthrough.
- D. A real target IP.

### Day 87

**Calendar:** [Day 87](04-90-day-calendar.md#day-87) · **Answer and examples:** [Day 87 key](06-quiz-answers.md#day-87).

**Question 1 — command choice (starter).** For **Rehearse a standalone timebox**, which is the best first, bounded action in the assigned practice lab?

- A. `date -Is; timedatectl status`
- B. Run an automated exploit against every discovered host.
- C. Expand the command to the entire adjacent subnet.
- D. Skip recording scope and output until a result appears.

**Question 2 — evidence interpretation.** During **Rehearse a standalone timebox**, a tool returns a result consistent with the current hypothesis, but it has not been independently confirmed. What should you record?

- A. The vulnerability is confirmed because the tool reported it.
- B. The exact command, target, timestamp, relevant output, and a provisional interpretation; mark the claim unconfirmed.
- C. Only the most interesting line, without the command or target.
- D. A stronger impact claim so the report reads clearly.

**Question 3 — practical next step.** Your first check for **Rehearse a standalone timebox** gives an ambiguous or negative result. Which response best advances the assessment?

- A. Repeat the same command unchanged until it succeeds.
- B. Try the same lead against unrelated hosts.
- C. Check the assumptions and inputs, make one evidence-led adjustment, record the result, then move to another observed lead if uncertainty remains.
- D. Mark the attack path impossible without noting what was tested.

**Question 4 — troubleshooting and reporting.** While practicing **Rehearse a standalone timebox**, a check fails or produces no useful result. What is the strongest note?

- A. “Failed.”
- B. “Not vulnerable.”
- C. “The tool is broken.”
- D. Record scope, time, command or request, relevant output, what the result does and does not establish, status (`Tried / no result` or `Untested`), and the next distinct action.

**Question 5 — integrated decision (challenge).**

OffSec suggests timeboxing standalone work. You hit the time limit with a plausible lead but no proof. What should you do?

- A. Record the lead, evidence, next check, and time spent; park it and move on.
- B. Claim initial access.
- C. Keep testing until the end of the day.
- D. Run an automated exploit tool.

### Day 88

**Calendar:** [Day 88](04-90-day-calendar.md#day-88) · **Answer and examples:** [Day 88 key](06-quiz-answers.md#day-88).

**Question 1 — command choice (starter).** For **Rehearse an AD transition and report**, which is the best first, bounded action in the assigned practice lab?

- A. `printf "Source -> destination -> evidence -> identity -> result\n"`
- B. Run an automated exploit against every discovered host.
- C. Expand the command to the entire adjacent subnet.
- D. Skip recording scope and output until a result appears.

**Question 2 — evidence interpretation.** During **Rehearse an AD transition and report**, a tool returns a result consistent with the current hypothesis, but it has not been independently confirmed. What should you record?

- A. The vulnerability is confirmed because the tool reported it.
- B. The exact command, target, timestamp, relevant output, and a provisional interpretation; mark the claim unconfirmed.
- C. Only the most interesting line, without the command or target.
- D. A stronger impact claim so the report reads clearly.

**Question 3 — practical next step.** Your first check for **Rehearse an AD transition and report** gives an ambiguous or negative result. Which response best advances the assessment?

- A. Repeat the same command unchanged until it succeeds.
- B. Try the same lead against unrelated hosts.
- C. Check the assumptions and inputs, make one evidence-led adjustment, record the result, then move to another observed lead if uncertainty remains.
- D. Mark the attack path impossible without noting what was tested.

**Question 4 — troubleshooting and reporting.** While practicing **Rehearse an AD transition and report**, a check fails or produces no useful result. What is the strongest note?

- A. “Failed.”
- B. “Not vulnerable.”
- C. “The tool is broken.”
- D. Record scope, time, command or request, relevant output, what the result does and does not establish, status (`Tried / no result` or `Untested`), and the next distinct action.

**Question 5 — integrated decision (challenge).**

An AD transition works, but the notes omit the account and source host. What is missing?

- A. No important detail.
- B. The context needed to reproduce and attribute the transition; add source identity, destination, evidence, and result.
- C. The target's operating system only.
- D. A longer command list.

### Day 89

**Calendar:** [Day 89](04-90-day-calendar.md#day-89) · **Answer and examples:** [Day 89 key](06-quiz-answers.md#day-89).

**Question 1 — command choice (starter).** For **Workstation and report rehearsal**, which is the best first, bounded action in the assigned practice lab?

- A. `pandoc --version; python3 playbook/scripts/validate_report.py --help`
- B. Run an automated exploit against every discovered host.
- C. Expand the command to the entire adjacent subnet.
- D. Skip recording scope and output until a result appears.

**Question 2 — evidence interpretation.** During **Workstation and report rehearsal**, a tool returns a result consistent with the current hypothesis, but it has not been independently confirmed. What should you record?

- A. The vulnerability is confirmed because the tool reported it.
- B. The exact command, target, timestamp, relevant output, and a provisional interpretation; mark the claim unconfirmed.
- C. Only the most interesting line, without the command or target.
- D. A stronger impact claim so the report reads clearly.

**Question 3 — practical next step.** Your first check for **Workstation and report rehearsal** gives an ambiguous or negative result. Which response best advances the assessment?

- A. Repeat the same command unchanged until it succeeds.
- B. Try the same lead against unrelated hosts.
- C. Check the assumptions and inputs, make one evidence-led adjustment, record the result, then move to another observed lead if uncertainty remains.
- D. Mark the attack path impossible without noting what was tested.

**Question 4 — troubleshooting and reporting.** While practicing **Workstation and report rehearsal**, a check fails or produces no useful result. What is the strongest note?

- A. “Failed.”
- B. “Not vulnerable.”
- C. “The tool is broken.”
- D. Record scope, time, command or request, relevant output, what the result does and does not establish, status (`Tried / no result` or `Untested`), and the next distinct action.

**Question 5 — integrated decision (challenge).**

The PDF renders, but a proof screenshot is missing. What is the right conclusion?

- A. The report is ready because the PDF exists.
- B. Rendering passed, but report completeness failed; add/review required evidence before considering it complete.
- C. The screenshot can be fabricated.
- D. Re-rendering will recover the evidence.

### Day 90

**Calendar:** [Day 90](04-90-day-calendar.md#day-90) · **Answer and examples:** [Day 90 key](06-quiz-answers.md#day-90).

**Question 1 — command choice (starter).** For **Light review and readiness decision**, which is the best first, bounded action in the assigned practice lab?

- A. `python3 study/scripts/progress.py report`
- B. Run an automated exploit against every discovered host.
- C. Expand the command to the entire adjacent subnet.
- D. Skip recording scope and output until a result appears.

**Question 2 — evidence interpretation.** During **Light review and readiness decision**, a tool returns a result consistent with the current hypothesis, but it has not been independently confirmed. What should you record?

- A. The vulnerability is confirmed because the tool reported it.
- B. The exact command, target, timestamp, relevant output, and a provisional interpretation; mark the claim unconfirmed.
- C. Only the most interesting line, without the command or target.
- D. A stronger impact claim so the report reads clearly.

**Question 3 — practical next step.** Your first check for **Light review and readiness decision** gives an ambiguous or negative result. Which response best advances the assessment?

- A. Repeat the same command unchanged until it succeeds.
- B. Try the same lead against unrelated hosts.
- C. Check the assumptions and inputs, make one evidence-led adjustment, record the result, then move to another observed lead if uncertainty remains.
- D. Mark the attack path impossible without noting what was tested.

**Question 4 — troubleshooting and reporting.** While practicing **Light review and readiness decision**, a check fails or produces no useful result. What is the strongest note?

- A. “Failed.”
- B. “Not vulnerable.”
- C. “The tool is broken.”
- D. Record scope, time, command or request, relevant output, what the result does and does not establish, status (`Tried / no result` or `Untested`), and the next distinct action.

**Question 5 — integrated decision (challenge).**

Your tracker is 100% checked, but several readiness items are still `Not attempted`. What is the best decision?

- A. Declare readiness based on completion percentage.
- B. Extend the plan and demonstrate the missing skills; the tracker records activity, not exam readiness.
- C. Delete the rubric.
- D. Schedule the exam immediately.

## Answer key

Open the [separate answer key](06-quiz-answers.md) only after completing the question set.
