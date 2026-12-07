---
title: "HTTP Service — OSCP Study Summary"
clip: pwk-005
tags:
  - oscp/pwk-video
  - oscp/http-service
---
# HTTP Service — OSCP Study Summary

[← SSH Service](004%20-%20SSH%20Service%20%E2%80%94%20OSCP%20Study%20Summary.md) · [↑ Summary index](README.md) · [Docs home](../README.md) · [Service Management →](006%20-%20Service%20Management%20%E2%80%94%20OSCP%20Study%20Summary.md)

**Search tags:** #oscp/clip/pwk-005 #oscp/http-service

## Contents

- [Summary](#summary)
- [Interpretation](#interpretation)
- [Exam workflow](#exam-workflow)
- [Commands](#commands)
- [References](#references)

## Summary

- Learn to start a local web service, change a controlled test page, and verify the returned content through localhost. This helps validate your lab setup; it is not a direct OSCP target objective.
- A start message alone is not the full check; request `http://127.0.0.1/` and inspect the returned content.
- `127.0.0.1` tests the service from the same machine; it does not prove remote reachability.
- `>` replaces `/var/www/index.html`. Confirm the path before running the example because it overwrites the existing page.
- Stop a temporary service after the lab check and restore any changed web-root file.

## Interpretation

- The HTTP response is the service check: request `http://127.0.0.1/` and confirm the expected page content.
- `127.0.0.1` is loopback, so this proves only local service behavior. A second authorized host is needed to test remote reachability.
- `echo ... > /var/www/index.html` overwrites the default page. Back it up or use a disposable lab page when the existing content matters.
- Stop temporary services when the check is complete.

## Exam workflow

1. **Start the local web server:**

   ```bash
   sudo service apache2 start
   ```

A start message indicates the service manager accepted the request; continue to an HTTP request to confirm it serves content.

2. **Back up and replace the test page:**

   ```bash
   sudo cp /var/www/index.html /var/www/index.html.bak
   printf '%s\n' 'Kali Linux rocks' | sudo tee /var/www/index.html
   ```

The transcript uses `echo ... > /var/www/index.html`; this equivalent first preserves the original page, then writes the test text. `tee` writes the file with elevated permissions.

3. **Request the page locally:**

   ```bash
   curl -i http://127.0.0.1/
   ```

Confirm an HTTP success status and the body `Kali Linux rocks`. This proves local HTTP service and document-root behavior, not remote reachability.

4. **Restore and stop the service:**

   ```bash
   sudo mv /var/www/index.html.bak /var/www/index.html
   sudo service apache2 stop
   ```

## Commands
**Master command sheet:** [master command sheet](149%20-%20PEN-200%20%E2%80%94%20Master%20Command%20Sheet.md).

The clip's commands are shown in the workflow. These additional checks make the HTTP response and cleanup explicit; the example is for a Kali lab VM, not an exam target.

```bash
sudo service apache2 start
curl -i http://127.0.0.1/
sudo service apache2 stop
```

`curl -i` displays response headers and body. Check for a successful HTTP status and the expected page body. Follow the workflow's backup/restore steps before changing the document root.


## References

- [Apache HTTP Server documentation](https://httpd.apache.org/docs/)
- [curl manual](https://curl.se/docs/manpage.html)
- [Authoritative References List](https://help.offsec.com/hc/en-us/articles/37192004980628-Authoritative-References-List-OSCP#h_01JTG7JZSXQ3P7C7NERQWSJBDN)
- [Current OSCP+ Exam Guide](https://help.offsec.com/hc/en-us/articles/360040165632-OSCP-Exam-Guide)

[← SSH Service](004%20-%20SSH%20Service%20%E2%80%94%20OSCP%20Study%20Summary.md) · [↑ Summary index](README.md) · [Docs home](../README.md) · [Service Management →](006%20-%20Service%20Management%20%E2%80%94%20OSCP%20Study%20Summary.md)
