# 3. Web enumeration and validation

Use this after a web port appears in the scoped service scan. Work from observable behavior: identify the site, map reachable content, then test one evidence-based hypothesis at a time. Do not use automatic exploitation or SQLmap.

## Identify the application

```bash
export URL="http://$TARGET"
date -Is
curl -sS -D "$HOSTDIR/02-enumeration/http/headers.txt" -o "$HOSTDIR/02-enumeration/http/index.html" "$URL/"
whatweb "$URL"
```

Record status code, redirects, title, server/framework clues, cookies, and the saved response path. A banner is a lead; verify the actual application and version before researching a flaw.

```bash
curl -sS -I "$URL/"
curl -sS "$URL/robots.txt"
curl -sS "$URL/sitemap.xml"
```

If the site redirects, preserve the original host name in `Host`/DNS mapping where appropriate. Add only evidence-backed names to `/etc/hosts`; note the exact source and time.

## Map content at a measured rate

Use an installed SecLists wordlist or a smaller list when the response is slow. DirBuster is named by OffSec as an allowed example; Gobuster is not named but its directory-discovery feature does not perform exploitation. Keep the rate moderate, stay on one target, and stop if the service becomes unstable.

```bash
gobuster dir -u "$URL" -w "$WORDLIST" -t 10 -o "$HOSTDIR/02-enumeration/http/gobuster.txt"
```

Kali's installed SecLists examples:

```bash
export WORDLIST='/usr/share/seclists/Discovery/Web-Content/common.txt'
export WORDLIST_SMALL='/usr/share/seclists/Discovery/Web-Content/raft-small-words.txt'
test -r "$WORDLIST" && test -r "$WORDLIST_SMALL"
```

Record the wordlist path, thread count, status codes of interest, and output. Follow discovered directories manually. If responses become slow or unstable, stop and reduce request rate.

```bash
dirb "$URL" "$WORDLIST" -o "$HOSTDIR/02-enumeration/http/dirb.txt"
```

Use either directory tool, not both by default. Check `robots.txt`, page source, JavaScript references, forms, upload features, and authentication boundaries by hand. Do not blindly run every scanner.

## Test a specific hypothesis

Use Burp Suite Community or browser developer tools to inspect a request and change one input at a time. Save a sanitized request/response excerpt in the private host folder. Burp is explicitly named as an example in the guide; verify feature limits and never use automated attack features that perform restricted mass testing.

```bash
curl -sS -i -X GET "$URL/KNOWN_PATH" -H 'Accept: */*'
```

For a form or parameter, record the baseline, one controlled input, response difference, and the next check. A changed error is not by itself proof of injection or access.

Nikto is named by OffSec, but broad checks can be noisy. Use only when appropriate to the target and time; record its version, exact invocation, and output. Do not treat its findings as confirmed vulnerabilities.

```bash
nikto -host "$URL" -output "$HOSTDIR/02-enumeration/http/nikto.txt"
```

Do not use SQLmap: automatic exploitation is restricted. For a suspected injection, use a manual, minimal validation approach based on course material, retain the original request and response, and avoid modifying or extracting data beyond what is needed to prove the issue.

## Next decision

If a path exposes source, configuration, backup, or credentials, preserve the path and response evidence, then check whether the information explains another observed service. If no lead is confirmed, mark the hypothesis `Tried / no result` and return to the service inventory.
