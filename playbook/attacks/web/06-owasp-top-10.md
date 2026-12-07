# OWASP Top 10:2025 — practical test map

**Previous:** [Command injection](05-command-injection.md) · **Index:** [Attack notes](README.md) · **Next:** [Attack index](../README.md)

OWASP Top 10 is a web-risk awareness list, not an exam syllabus or scoring prediction. PEN-200 hands-on web work most directly supports injection, authentication, access-control, and configuration checks. For each category, test only a feature you actually observed. Use the OWASP WSTG linked below for full test objectives and remediation context.

## Before any web test

1. Confirm `$TARGET`, port, virtual host, and `$URL` are in scope.
2. Record baseline request, response status, redirect, body length, and time.
3. Change one input or authorization condition at a time.
4. Use a low-impact value and stop when the behavior is established.
5. Save request/response evidence in the host's `02-enumeration/http/` folder.
6. Do not use SQLmap or automated exploitation; OffSec explicitly prohibits SQLmap in the exam.

```bash
export URL="http://$TARGET"
curl -sS -D "$HOSTDIR/02-enumeration/http/baseline.headers" \
  -o "$HOSTDIR/02-enumeration/http/baseline.body" "$URL/"
date -Is
```

## A01:2025 — Broken Access Control

**What to check:** object IDs, role-gated pages, file paths, and actions that should be restricted to another test account.

**Lab example:** while logged in as the low-privilege lab user, compare its own record (`id=1001`) with a second test record (`id=1002`). Do not use real user data.

```bash
curl -sS -i -b "$COOKIE_JAR" "$URL/profile?id=1001"
curl -sS -i -b "$COOKIE_JAR" "$URL/profile?id=1002"
```

**Capture:** both request paths, account role, response status/body difference, and whether the second object was actually accessible. A changed status alone does not confirm unauthorized access.

## A02:2025 — Security Misconfiguration

**What to check:** exposed admin/debug pages, directory listing, default content, verbose errors, unsafe HTTP methods, and configuration files disclosed by the application.

```bash
curl -sS -i "$URL/robots.txt"
curl -sS -i -X OPTIONS "$URL/"
curl -sS -i "$URL/.well-known/security.txt"
```

Follow only paths suggested by page source, robots, links, or service evidence. Record the exact exposed content and impact; do not download arbitrary files from exam targets unless necessary to compromise the target under the guide.

## A03:2025 — Software Supply Chain Failures

**What to check:** exposed package manifests, plugin/module versions, build metadata, and outdated components that are directly reachable on the target.

Use `whatweb`, response headers, page source, and the application's own version page to identify the exact component. Cross-check an advisory and affected-version range in the vendor's source. A version string alone does not establish a vulnerable configuration. Avoid downloading or executing untrusted packages.

## A04:2025 — Cryptographic Failures

**What to check:** plaintext transport, weak or expired TLS certificates, password hashes without salts, and sensitive values exposed in URLs or responses.

```bash
openssl s_client -connect "$TARGET:443" -servername "$DOMAIN" -showcerts </dev/null
```

Record negotiated protocol/cipher, certificate dates/name, and the exact observation. Do not claim a cryptographic flaw from a self-signed certificate alone. Use [password/hash notes](../01-passwords-and-hashes.md) for hash handling.

## A05:2025 — Injection

**What to check:** inputs reflected into SQL, operating-system commands, templates, LDAP, or other interpreters. Begin with one harmless syntax marker and compare it with baseline. The dedicated [SQL injection checklist](02-sql-injection.md) covers the common OSCP lab case.

For command injection, use only an isolated training app or a target-specific non-destructive proof. Do not use a shell-spawning payload just to confirm an input is interpreted as a command.

## A06:2025 — Insecure Design

**What to check:** missing workflow steps, trust assumptions, or a business rule that can be bypassed by changing request order or repeating an action.

**Lab example:** create two test records and compare allowed state transitions using the same account. Record the expected workflow from the UI, the single changed request, and the actual state. This category is usually contextual and may not map to a direct OSCP foothold.

## A07:2025 — Authentication Failures

**What to check:** exposed login/reset flows, default credentials supported by service evidence, weak session handling, and credential material recovered from an authorized file or service.

Use one supplied or evidence-derived username and one known/recovered credential at a time. See [passwords and hashes](../01-passwords-and-hashes.md). Do not run online wordlist attempts under this playbook until OffSec confirms the exact action is allowed; the current guide does not define clear bounds.

## A08:2025 — Software or Data Integrity Failures

**What to check:** trust in unsigned/unverified files, unsafe update/import features, or application data that can be altered by an unauthorized user.

In a lab, use a disposable record or package. Compare a trusted checksum or signature with the application's result. Do not replace production-like files or install a payload merely to test an integrity hypothesis.

## A09:2025 — Security Logging and Alerting Failures

**What to check:** whether a small, controlled test action is recorded in a lab application you administer. This is generally a defensive validation topic, not a primary OSCP foothold path.

Record one test event and the corresponding authorized log entry. Do not disable logs, evade detection, or flood the service. Never assume “no visible alert” means no logging exists.

## A10:2025 — Mishandling of Exceptional Conditions

**What to check:** predictable failure handling, stack traces, inconsistent state, or error paths triggered by malformed but bounded input.

Use one short, harmless malformed value in an authorized lab. Capture the request, status, and error. Stop if the test causes instability or data changes. Do not send oversized/fuzzed payload sets to exam targets.

## Relevance and source

Use the [2025 OWASP Top 10](https://owasp.org/Top10/2025/) and the [versioned WSTG v4.2](https://owasp.org/www-project-web-security-testing-guide/v42/) for test objectives. Most categories are supporting context; prioritize observed application behavior, PEN-200 objectives, and the current exam control panel.

**Previous:** [Command injection](05-command-injection.md) · **Index:** [Attack notes](README.md) · **Next:** [Attack index](../README.md)
