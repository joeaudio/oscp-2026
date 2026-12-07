# OSCP-style web exploitation checklist

**Previous:** [Web attack notes](README.md) · **Index:** [Attack notes](README.md) · **Next:** [Manual SQL injection](02-sql-injection.md)

Use this as a decision guide after HTTP/HTTPS is confirmed. Most exam web footholds are found by careful content discovery, application behavior, exposed files, weak configuration, or a version-specific issue. The OWASP Top 10 is context, not a promise that every category appears. Start from the page and request you actually observed; use one low-impact test at a time.

## 0. Set context and capture a baseline

```bash
export URL="http://$TARGET"
mkdir -p "$HOSTDIR/02-enumeration/http"
date -Is
curl -sS -D "$HOSTDIR/02-enumeration/http/baseline.headers" \
  -o "$HOSTDIR/02-enumeration/http/baseline.body" "$URL/"
curl -sS -I "$URL/"
```

Record scheme, port, virtual host, redirects, title, status, server header, cookies, forms, and visible links. Browse with Burp's configured browser; keep Intercept off until editing one request. Add one origin to Target scope. See [Burp setup and examples](../../tools/web/burp-community/01-tool-notes.md).

## 1. Discover content and virtual hosts

Look at links, robots.txt, sitemap.xml, page source, JavaScript, response headers, certificate names, and DNS before choosing a wordlist. Start with common paths and a low request rate.

```bash
curl -sS "$URL/robots.txt"
curl -sS "$URL/sitemap.xml"
gobuster dir -u "$URL" -w /usr/share/seclists/Discovery/Web-Content/common.txt \
  -t 5 -o "$HOSTDIR/02-enumeration/http/gobuster-common.txt"
# Use a vhost list only after evidence suggests multiple hostnames.
ffuf -u "http://$TARGET/" -H "Host: VHOST.$DOMAIN" \
  -w /usr/share/seclists/Discovery/DNS/namelist.txt:VHOST -t 3 \
  -of json -o "$HOSTDIR/02-enumeration/http/vhosts.json"
```

Check each result manually; status/size filters depend on the site's normal not-found response. Do not recurse through a large wordlist by default. Record path, status, response size, and next check.

## 2. Authentication and sessions

Use a provided or recovered credential once, or a disposable lab account. Compare anonymous and authenticated access to the same page. Inspect cookie flags, session changes after login/logout, redirects, and reset behavior.

```bash
curl -sS -i "$URL/account"
curl -sS -i -b "$COOKIE_JAR" "$URL/account"
```

Use the browser to submit a disposable lab login, then inspect the captured request in Burp. Do not put a password in a curl command, shell history, transcript, screenshot, or public note. Cookie files contain session secrets: keep them in the private workspace. Do not perform online wordlist guessing or password spraying without explicit current OffSec approval.

## 3. Authorization / IDOR / path access

If the page uses an object identifier, compare the logged-in test user's own record with another disposable test record. Change one identifier, role, or method at a time. Confirm the protected data/action was actually accessible.

```http
GET /profile?id=1001 HTTP/1.1
Host: TARGET_HOST
Cookie: session=REDACTED_LAB_SESSION

GET /profile?id=1002 HTTP/1.1
Host: TARGET_HOST
Cookie: session=REDACTED_LAB_SESSION
```

Never test real people's records. A 200 response alone does not prove an access-control flaw; compare the returned object and role.

### Form fields and parameter tampering

Use Burp to compare the browser form with the server's decision. Inspect HTML source and the captured request for hidden fields and submit buttons; a hidden input is still client-controlled. In a disposable lab, change one field and compare the result. Common candidates include `id`, `user`, `role`, `price`, `quantity`, `redirect`, `file`, and a submit-button value, but only test fields actually sent by the application.

```bash
# Baseline observed form; replace path and fields with captured values.
curl -sS -i -b "$COOKIE_JAR" -d 'item=1001&quantity=1' "$URL/cart/update"
# Change only one observed value in an authorized lab.
curl -sS -i -b "$COOKIE_JAR" -d 'item=1001&quantity=2' "$URL/cart/update"
# Encode a query value with curl rather than hand-building percent escapes.
curl -sS -i -G --data-urlencode 'redirect=/account?tab=profile' "$URL/login"
# Keep JSON only if the observed endpoint uses JSON.
curl -sS -i -H 'Content-Type: application/json' \
  --data '{"item":"1001","quantity":1}' "$URL/api/cart"
```

Changing a hidden `role=admin` value is a lab hypothesis, not a guaranteed bypass. If ignored, note it and move on. Do not alter real order values, create charges, change passwords, or submit destructive actions on exam systems. Capture the before/after response and stop at minimum proof.

## 4. SQL injection

Use [manual SQL injection steps and input list](02-sql-injection.md). Start from baseline, then use quote/error comparison, a true/false pair, and minimal column-count checks only when the page behavior supports them. Do not dump unrelated records or use SQLmap (prohibited by the current guide).

## 5. Command injection

Only test a field that appears to invoke a server command (for example, a diagnostic/ping field). In a lab, use a harmless identity marker. Compare baseline and one separator per request; select Linux or Windows syntax based on observed server clues.

```text
Linux:   ; id
Linux:   && id
Linux:   | id
Linux:   $(id)
Windows: & whoami
Windows: | whoami
```

Confirm output appears in the server response or other direct evidence. Do not add file writes, persistence, or an interactive shell just to confirm interpretation. If command injection is confirmed, research the exact context and use the smallest necessary access proof.

## 6. Path traversal and file inclusion

Use only when a parameter or route selects a file/path. First request a harmless known OS file in an authorized lab and compare with the baseline. Try one normalized traversal form, then one encoding variation only if the first result suggests filtering.

```bash
curl -sS -G -i --data-urlencode 'file=../../../../etc/passwd' "$URL/view.php"
curl -sS -G -i --data-urlencode 'file=..%2f..%2f..%2f..%2fetc%2fpasswd' "$URL/view.php"
# Once-encoded and double-encoded forms are separate hypotheses.
curl -sS -G -i --data-urlencode 'file=%2e%2e%2f%2e%2e%2fetc%2fhostname' "$URL/view.php"
curl -sS -G -i --data-urlencode 'file=%252e%252e%252f%252e%252e%252fetc%252fhostname' "$URL/view.php"
```

For a Windows lab, use `C:\Windows\win.ini`. Do not retrieve unrelated credentials/configuration; capture only the lines needed to prove access.

## 7. File upload and file-type validation

Upload flaws often depend on a mismatch between the client form, request metadata, saved filename, file bytes, and the server's handler. A client-side `accept="image/png"` value is only a browser hint. Do not change several properties at once: the aim is to learn which check is being applied.

### Capture the real form/request

1. Upload an ordinary harmless file through the UI.
2. In Burp Proxy HTTP history, find the exact `POST` and send it to Repeater.
3. Record the form field name, filename, per-part `Content-Type`, hidden fields, CSRF value, cookie, response, and any returned/stored path.
4. Resend the unchanged request once to establish the baseline.

A multipart body commonly looks like this; the boundary and field names must come from the captured request, not this example:

```http
POST /upload HTTP/1.1
Host: TARGET_HOST
Cookie: session=REDACTED_LAB_SESSION
Content-Type: multipart/form-data; boundary=----BurpBoundary

------BurpBoundary
Content-Disposition: form-data; name="avatar"; filename="profile.png"
Content-Type: image/png

[ordinary PNG file bytes]
------BurpBoundary
Content-Disposition: form-data; name="csrf"

REDACTED_LAB_TOKEN
------BurpBoundary--
```

Burp Repeater maintains the boundary if you edit a captured request. If using curl, let curl generate the multipart boundary:

```bash
# Ordinary baseline; replace avatar and csrf with captured field names.
curl -sS -i -b "$COOKIE_JAR" -F 'avatar=@./probe.txt;type=text/plain' \
  -F 'csrf=LAB_TOKEN' "$URL/upload"
```

### Change one validation property at a time

Use a harmless marker file in an isolated lab. These are hypotheses from common training exercises, not a guaranteed bypass sequence:

| Check | Repeater change | What it tests |
| --- | --- | --- |
| Filename extension | `profile.txt` → `profile.php` | Whether the final extension is allowlisted |
| Double extension | `probe.php.jpg` or `probe.jpg.php` | Whether code checks the first or last extension; behavior is server-specific |
| Case sensitivity | `probe.PHP` | Whether extension matching is case-sensitive |
| Per-part MIME | `text/plain` → `image/png` | Whether the server trusts the client-supplied part header |
| Form field | captured `avatar` name | Whether the application expects a specific field, e.g. `file`, `avatar`, or `upload` |
| Extra form field | preserve/change one observed `submit`, `upload`, `id`, or CSRF field | Whether server logic depends on a submit flag or hidden value |
| File bytes | harmless text vs a real image with same allowed extension | Whether content is parsed/validated beyond filename/MIME |
| Storage behavior | follow the returned link or observed page reference | Whether the file is stored, renamed, normalized, or directly retrievable |

Example with curl after the real field and submit values are observed:

```bash
# Send a harmless text marker with a changed filename and declared MIME type.
curl -sS -i -b "$COOKIE_JAR" \
  -F 'avatar=@./probe.txt;filename=probe.php.jpg;type=image/jpeg' \
  -F 'submit=Upload' -F 'csrf=LAB_TOKEN' "$URL/upload"
```

Inspect the response and then request only the returned/observed upload path. If a lab requires checking server-side interpretation, use a non-shell marker file such as `<?php echo "UPLOAD_MARKER"; ?>` and confirm the page displays that exact text. Do not add command execution or a callback merely to prove the upload was interpreted. A successful upload to static storage is not remote code execution.

If a real image must be tested, use a disposable image you created locally; do not alter or forge exam evidence. `file ./probe.png` and `xxd -l 16 -g 1 ./probe.png` help verify its actual bytes. Stop after the first clear behavior and record which property mattered. Avoid obsolete null-byte tricks, huge files, polyglot payloads, or unbounded extension lists unless a specific authorized lab explicitly teaches that parser behavior.

## 8. Cross-site scripting

XSS is usually lower priority for OSCP machine access, but may explain a web behavior. Use a harmless text marker first to locate reflection. In a disposable lab, try a non-destructive visible proof only if the output context suggests HTML/JavaScript execution.

```text
Plain reflection marker: OSCP-xss-check-123
HTML context check:     <b>OSCP-xss-check-123</b>
JavaScript string check: ';alert(1)//
```

Do not use cookie theft, external callbacks, or another user's session. Record the exact context and whether the browser rendered the marker as text or markup.

## 9. XML external entities (XXE)

Only test an observed XML upload/API/parser using a harmless local lab fixture. First submit ordinary well-formed XML. If an entity parser is indicated, use a lab-only entity that reads a harmless file such as `/etc/hostname`; never point it at unrelated files, cloud metadata, or external servers. If the response is unchanged or parser rejects the input, stop and mark it unconfirmed.

## 10. Server-side template injection

Only test a field that the application visibly renders as a template. Compare ordinary text with a harmless arithmetic expression:

```text
{{7*7}}
${7*7}
<%= 7*7 %>
```

Rendered `49` is a lead, not sufficient to identify a template engine or prove code execution. Research the confirmed engine/version and stop at the minimum impact needed.

## 11. SSRF and URL fetchers

Only inspect an application feature that explicitly fetches a URL (import, preview, webhook test). In a lab, first request a service you control and observe whether the backend made the request. Do not probe internal address ranges, cloud metadata, or third-party sites. SSRF is uncommon as a direct OSCP foothold; do not spend time without strong evidence.

## 12. Default files, backups, and exposed source

Follow page links, robots/sitemap references, observed framework names, and discovered backup suffixes. Request one plausible path at a time; avoid dumping arbitrary directories. If source or config is exposed, keep it private, identify the exact product/version, search vendor advisories, and check whether the affected condition matches.

```bash
curl -sS -i "$URL/robots.txt"
curl -sS -i "$URL/.git/HEAD"
curl -sS -i "$URL/config.php.bak"
```

These paths are examples, not an exhaustive brute-force list. A 200/403 response is not enough; inspect the body and avoid publishing secrets.

## 13. Version-specific vulnerability validation

Identify exact product, version, route, and relevant configuration from at least two independent observations where practical. Check vendor advisories and source code; see [exploit research](../04-exploit-research.md). Match prerequisites before running a public PoC. Prefer a read-only check or minimal authorized proof. Do not run generic vulnerability scanners, mass checks, or auto-exploitation.

## 14. Evidence and next step

For every attempted idea, record: timestamp; exact request/command; baseline; one changed input; status/body/behavior difference; conclusion (`Untested`, `Tried / no result`, `Confirmed`, `Blocked`); evidence filename; next action. If nothing changes, do not repeat without new evidence. Continue to another observed feature or service.

**Previous:** [Web attack notes](README.md) · **Index:** [Attack notes](README.md) · **Next:** [Manual SQL injection](02-sql-injection.md)
