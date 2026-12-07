# Local synthetic web lab

![Labs pixel-art banner](../docs/assets/banners/labs-README.svg)

[← Exam playbook](../playbook/README.md) · [Home](../README.md) · [Next: Documentation →](../docs/README.md)

## Contents

- [Run the lab](#run-the-lab)
- [Practice tasks](#practice-tasks)
- [Write up a finding](#write-up-a-finding)
- [Related study material](#related-study-material)

## Run the lab

Needs only Python 3. It binds to loopback, uses invented data, stores nothing, and has no connection to OffSec infrastructure. Do not change the bind address or expose it to another network; the app is intentionally vulnerable.

```sh
python3 -m unittest tests.test_web_lab
python3 labs/web/app.py
# in another terminal:
curl -i http://127.0.0.1:8765/
```

## Practice tasks

Complete these without opening the source first:

1. Map endpoints from HTML and `robots.txt`. Record status/length for each.
2. Find a client-controlled value that changes `/admin` from 403 to 200.
3. Read the synthetic private file through `/files` without an absolute path.
4. Prove that one search input returns all three documents and a paired input returns none. Explain why this is more convincing than a single SQL error.
5. Inspect `labs/web/app.py`. Point to the exact trust-boundary mistake for each finding and describe a server-side fix.

## Write up a finding

Use the target template and write one finding in [`labs/templates/01-finding-report.md`](templates/01-finding-report.md).

## Related study material

Lessons [03](../study/lessons/03-web-method.md), [04](../study/lessons/04-web-attacks.md), and [05](../study/lessons/05-sqli.md) have staged hints and checks. Stop the lab with Ctrl-C. It does not provide a full OSCP host or AD environment.

[← Exam playbook](../playbook/README.md) · [Home](../README.md) · [Next: Documentation →](../docs/README.md)
