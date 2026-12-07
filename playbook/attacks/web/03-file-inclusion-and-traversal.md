# File inclusion and path traversal

**Previous:** [Manual SQL injection](02-sql-injection.md) · **Index:** [Attack notes](README.md) · **Next:** [File upload checks](04-file-upload.md)

Use this only when an observed route or parameter selects a file. Read the [web test workflow](01-web-test-workflow.md#6-path-traversal-and-file-inclusion) for the full request/evidence sequence.

## Order

1. Capture a normal request and response in Burp or `curl`; identify the exact filename/path field.
2. In an authorized lab, request one harmless known file and compare the response. Use the target OS clue to choose a safe file.
3. Try one normalized traversal form. Change encoding only if the response suggests a filter or normalization step.
4. Record the request, status, relevant response lines, timestamp, and file path. Stop after the minimum proof; do not retrieve unrelated secrets.

```bash
# Lab-only illustration; replace the route and parameter with observed values.
curl -sS -G -i --data-urlencode 'file=../../../../etc/hostname' "$URL/view.php"
```

A 200 response alone does not prove file inclusion. Confirm that returned content is the requested file and distinguish a path error from a permission or application error. Double encoding is a separate hypothesis, not a default second attempt.

**Previous:** [Manual SQL injection](02-sql-injection.md) · **Index:** [Attack notes](README.md) · **Next:** [File upload checks](04-file-upload.md)
