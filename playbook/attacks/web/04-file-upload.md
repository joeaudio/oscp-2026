# File upload checks

**Previous:** [File inclusion and traversal](03-file-inclusion-and-traversal.md) · **Index:** [Attack notes](README.md) · **Next:** [Command injection](05-command-injection.md)

Use only when an application exposes an upload feature. Follow the complete multipart and Burp procedure in the [web test workflow](01-web-test-workflow.md#7-file-upload-and-file-type-validation).

## Check in order

1. Submit an ordinary harmless file and capture the exact request in Burp.
2. Record field names, filename, declared MIME type, file bytes, hidden fields, CSRF field, response, and any returned path.
3. Resend the unchanged request as a baseline.
4. Change exactly one observed property at a time: extension, filename case, declared MIME type, harmless file content, or observed form field.
5. Request only the path returned by the application. Distinguish a stored file from server-side interpretation; a successful upload is not code execution.
6. Stop at the minimum reproducible evidence and record the application behavior and remediation.

Use a harmless marker in an isolated lab. Do not upload a shell or executable unless the specific authorized lab explicitly requires it. Do not fabricate or alter evidence.

**Previous:** [File inclusion and traversal](03-file-inclusion-and-traversal.md) · **Index:** [Attack notes](README.md) · **Next:** [Command injection](05-command-injection.md)
