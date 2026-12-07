# Command injection checks

**Previous:** [File upload checks](04-file-upload.md) · **Index:** [Attack notes](README.md) · **Next:** [OWASP Top 10 map](06-owasp-top-10.md)

Only test an observed field that appears to reach a server-side command. Use a harmless identity marker in an isolated lab and compare one request at a time. The full request and evidence sequence is in the [web test workflow](01-web-test-workflow.md#5-command-injection).

```text
Linux examples:   ; id     && id     | id     $(id)
Windows examples: & whoami  | whoami
```

Select syntax from evidence about the server and application context. Confirm that the output came from the server, not a client-side error. Do not add file writes, persistence, or a callback just to prove command execution. Record the baseline, exact changed input, response, timestamp, and evidence path.

**Previous:** [File upload checks](04-file-upload.md) · **Index:** [Attack notes](README.md) · **Next:** [OWASP Top 10 map](06-owasp-top-10.md)
