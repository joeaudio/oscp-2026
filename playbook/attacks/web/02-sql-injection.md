# Manual SQL injection checklist

**Previous:** [Web test workflow](01-web-test-workflow.md) · **Index:** [Attack notes](README.md) · **Next:** [File inclusion and traversal](03-file-inclusion-and-traversal.md)

Use this only for an input that evidence suggests reaches a database in an authorized lab or assigned target. SQLmap is explicitly prohibited by the current OSCP guide. Manual tests should establish whether input changes query behavior, not extract unrelated records.

## 1. Map the request and baseline

Browse the application normally first. Record method, path, parameters, cookies, and a baseline response. Test one field at a time, including hidden POST fields only when observed in the browser or Burp request.

```bash
export URL="http://$TARGET/item.php"
curl -sS -G -D "$HOSTDIR/02-enumeration/http/sql-baseline.headers" \
  --data-urlencode 'id=7' "$URL" \
  -o "$HOSTDIR/02-enumeration/http/sql-baseline.body"
```

Record status, response length, visible record, and any stable application message. Do not put cookies or credentials directly in a transcript; use a private cookie jar if the workflow requires authentication.

## 2. Check whether syntax affects behavior

Try a single quote, then a paired quote only if the field appears string-based. The exact parser differs by database; a server error is a lead, not proof.

```bash
curl -sS -G -i --data-urlencode "id=7'" "$URL"
curl -sS -G -i --data-urlencode "id=7')" "$URL"
```

Compare with the baseline. Record the exact input and response. If the app normalizes/rejects it or response is unchanged, mark the test and move on.

### Small input list for a confirmed, observed parameter

Try these one at a time in Burp Repeater or with `curl --data-urlencode`. Start with the baseline type you observed. Stop when one test gives a repeatable signal; do not send the whole list blindly.

| Purpose | Example input | What to compare |
| --- | --- | --- |
| Quote handling | `7'` | SQL/parser error or consistent normalization |
| Double quote handling | `7"` | Response difference when a double-quoted context is plausible |
| Parenthesis context | `7')` | Whether the expression appears wrapped |
| Numeric true condition | `7 AND 1=1` | Baseline-like row/result |
| Numeric false condition | `7 AND 1=2` | Different/empty result vs true condition |
| Quoted true condition | `7' AND '1'='1` | Baseline-like response if a quoted context is supported |
| Quoted false condition | `7' AND '1'='2` | Different response from quoted true condition |
| Comment behavior | `7'-- ` | Whether trailing syntax is commented; syntax varies by database |
| Column-count clue | `ORDER BY 1`, then `ORDER BY 2` | Controlled error/change can bound displayed columns |

These are hypotheses, not a universal payload set. Do not use login bypass strings against unknown authentication forms. Do not dump unrelated tables or user records; establish only the issue and minimum relevant impact.

## 3. Compare true and false conditions

Only when the input syntax and baseline support a numeric expression, compare two conditions that should return different results:

```bash
curl -sS -G -i --data-urlencode 'id=7 AND 1=1' "$URL"
curl -sS -G -i --data-urlencode 'id=7 AND 1=2' "$URL"
```

For a confirmed quoted context, adapt one controlled pair, such as `7' AND '1'='1` and `7' AND '1'='2`. URL-encode values with `--data-urlencode`. Do not copy payloads from a different database context without checking the request and response.

**Evidence:** repeatable difference between true/false requests that is explained by query behavior. A single 500 response is not enough.

## 4. Error-based clues and database fingerprint

Use the error text already returned; do not trigger a long list of database errors. Check the vendor's database documentation after identifying a credible engine clue. Avoid printing server environment variables or extracting tables unrelated to the objective.

## 5. UNION checks only after column-count evidence

If true/false behavior confirms an injection and the page displays query results, determine column count with a small sequence and record each result. Stop as soon as the minimum needed to establish impact is shown.

```text
ORDER BY 1
ORDER BY 2
ORDER BY 3
```

These are illustrative inputs for an authorized lab, not a command to test every form. A visible ordering change/error can narrow column count; validate the final interpretation with the exact request/response pair.

## 6. Authentication forms

Do not begin with `OR 1=1` payloads on an unknown login. First establish the request fields and whether the application returns a useful difference with a single quote or a paired true/false test in a lab. Use disposable lab accounts and stop at proof of the condition. Do not enumerate or dump user tables.

## 7. Report the result

Record URL/path, method, parameter, baseline, controlled input, response difference, database/version evidence if known, and impact demonstrated. Keep credentials, cookies, and returned data private. Include only the minimum evidence needed for a technically competent reader to reproduce the finding.

Further reading: [OWASP WSTG: Testing for SQL Injection](https://owasp.org/www-project-web-security-testing-guide/v42/4-Web_Application_Security_Testing/07-Input_Validation_Testing/05-Testing_for_SQL_Injection/).

**Previous:** [Web test workflow](01-web-test-workflow.md) · **Index:** [Attack notes](README.md) · **Next:** [File inclusion and traversal](03-file-inclusion-and-traversal.md)
