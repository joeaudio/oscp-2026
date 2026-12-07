# Burp Suite Community Edition

[↑ Web testing](../README.md) · [All tool categories](../../README.md) · [Next: dirb →](../dirb/01-tool-notes.md)

Category: web

MANPAGE: NONE

Manual lookup: graphical tool; use the official documentation links below and the in-app help for the installed release.

Upstream documentation: [Burp documentation](https://portswigger.net/burp/documentation/desktop) · [Proxy settings](https://portswigger.net/burp/documentation/desktop/settings/tools/proxy) · [Browser setup](https://portswigger.net/burp/documentation/desktop/external-browser-config) · [Target scope](https://portswigger.net/burp/documentation/desktop/tools/target/scope)

Burp Community is useful in OSCP-style web work for inspecting one request, changing one value, and comparing the response. Use it as a manual proxy and request editor. Automated vulnerability scans and automated login guessing are not part of this playbook. The current OSCP FAQ names Burp Free; use the Community edition and inspect all features before exam day. Do not use Burp AI/AT or other AI features during the exam or report period.

## First launch and sane defaults

1. Start Burp Community from Kali's application menu or run `burpsuite`.
2. Select **Temporary project**. Community edition project state is held in memory; save required evidence separately into the private host folder.
3. Select **Use Burp defaults**, then start Burp.
4. Open **Proxy → Proxy settings** and confirm a running listener at **127.0.0.1:8080**. Keep it bound to loopback; do not bind to `0.0.0.0`.
5. Use **Proxy → Open browser** for the least setup. Burp's browser is already configured to use the proxy.
6. In **Target → Scope**, add only the observed target origin, for example `http://TARGET:80` or `https://TARGET:443`. Add a confirmed virtual-host name separately if needed. Do not add the whole lab subnet.
7. In **Proxy → Intercept**, leave **Intercept is off** for normal browsing. Turn it on only when you intend to pause and edit a specific request; forward or drop it, then turn interception off again.
8. In **Proxy → HTTP history**, enable the **Show only in-scope items** filter. Check that only the authorized host appears before testing.
9. In **Proxy settings → Request interception rules**, use the URL-in-target-scope condition if you choose to intercept only scoped requests. Keep response interception off unless a specific response needs inspection.

PortSwigger may change menu labels between releases. The values above are the safe baseline: loopback listener `127.0.0.1:8080`, one host in scope, intercept off by default, no broad upstream proxy, no active scan.

## External Firefox setup (if you need it)

Prefer Burp's built-in browser. If using Firefox:

1. Firefox → **Settings → Network Settings → Settings…**.
2. Choose **Manual proxy configuration**.
3. Set **HTTP Proxy** to `127.0.0.1`, **Port** to `8080`.
4. Enable **Also use this proxy for HTTPS** (or set HTTPS to the same host/port).
5. Leave SOCKS blank and do not enable proxying for unrelated traffic.
6. Visit `http://burpsuite` through the proxy or `http://127.0.0.1:8080/cert` and download Burp's CA certificate.
7. Firefox → **Privacy & Security → Certificates → View Certificates → Authorities → Import**. Select the downloaded certificate and trust it to identify websites. This is a per-browser local trust change; remove the CA when you no longer need Burp interception.
8. Return Firefox to **No proxy** after testing. Never install Burp's CA system-wide for this workflow.

For HTTPS errors, first check that Firefox is actually using `127.0.0.1:8080`, that the listener is running, and that the CA is imported in that Firefox profile. Do not disable certificate validation globally.

## Manual analysis workflow

1. Browse normally and find one relevant page/form/API call.
2. In HTTP history, select the request and record method, path, parameters, cookies/session role, status, and response length.
3. Right-click → **Send to Repeater**. Repeater lets you make a controlled change and resend one request manually.
4. Change one field at a time. Compare status, body, redirects, response time, and visible data with the baseline.
5. Use **Decoder** for URL/Base64/hex conversions and **Comparer** for two sanitized responses. Decoder is a representation helper; it does not establish exploitability.
6. Save only the minimum sanitized request/response that supports the finding under `$HOSTDIR/02-enumeration/http/`. Keep cookies, bearer tokens, passwords, and private records out of screenshots and public notes.
7. If there is no repeatable difference, mark `Tried / no result` and follow another evidence-backed lead.

## Repeater examples

These are shapes of controlled tests. Replace paths, parameter names, and values with fields observed in the application. Use only a disposable lab record or assigned target and stop after a minimum proof.

| Question | Baseline | One controlled change | Useful evidence |
| --- | --- | --- | --- |
| Does an item ID control a record? | `GET /item?id=1001` | Change only to a second lab-owned ID | Whether the other test record is actually returned |
| Is a value reflected? | `GET /search?q=alpha` | Change to `q=OSCPmarker123` | Exact response context and encoding of the marker |
| Does quoting alter a database-backed field? | observed `id=7` | `id=7'` then a true/false pair only if numeric context is supported | Repeatable body/row difference, not just HTTP 500 |
| Is a method restricted? | observed `GET /profile` | Send `OPTIONS /profile` or compare `GET` and `POST` only if the app uses both | Method response and authorization behavior |
| Does the same session enforce a role? | request as low-privilege lab account | Change only the object ID or role-owned route | Actual access to a second test account's record |

For SQL syntax, use [the manual SQLi checklist](../../../attacks/web/02-sql-injection.md). For other web tests, use [common web checks](../../../attacks/web/01-web-test-workflow.md) and the [OWASP map](../../../attacks/web/06-owasp-top-10.md). Do not copy payloads into fields that do not exist in the observed request.

## Troubleshooting

- **Nothing in HTTP history:** confirm the browser proxy and Burp listener; load an `http://` page once; make sure a browser extension has not overridden the proxy.
- **Page hangs:** switch Intercept off, then forward/drop any queued request.
- **HTTPS certificate warning:** install Burp CA in the external browser profile as above; do not weaken system trust settings.
- **Wrong virtual host:** use the observed hostname in the URL/Host header and keep the IP/port in scope as needed.
- **Too much noise:** close unrelated tabs, use Burp's in-scope filter, and clear history only after saving evidence.
- **Sensitive values in history:** do not save Burp's in-memory project; clear it after exporting sanitized evidence and close the temporary project.

Record Burp version, browser type, listener, target scope, test request, changed field, response difference, timestamp, and evidence filename. Scope and request details belong in the private host notes.

[↑ Web testing](../README.md) · [All tool categories](../../README.md) · [Next: dirb →](../dirb/01-tool-notes.md)
