---
title: "Finding Files — OSCP Study Summary"
clip: pwk-002
tags:
  - oscp/pwk-video
  - oscp/finding-files
---
# Finding Files — OSCP Study Summary

[← Introduction](001%20-%20Introduction%20%E2%80%94%20OSCP%20Study%20Summary.md) · [↑ Summary index](README.md) · [Docs home](../README.md) · [Services in Kali →](003%20-%20Services%20in%20Kali%20%E2%80%94%20OSCP%20Study%20Summary.md)

**Search tags:** #oscp/clip/pwk-002 #oscp/finding-files

## Contents

- [Summary](#summary)
- [Interpretation](#interpretation)
- [Exam workflow](#exam-workflow)
- [Commands](#commands)
- [References](#references)

## Summary

- Use `locate` for a fast database lookup, `which` to resolve an executable through `$PATH`, and `find` for a live recursive search; they answer different questions (transcript, lesson).
- The course locates `sbd.exe` with `updatedb` then `locate`, checks the Linux `sbd` executable with `which`, and searches for `sbd*` with `find`.
- `locate` can miss new files until its database refreshes; `which` misses files outside `$PATH`; `find /` searches the live filesystem but can be slow and produce permission errors.
- These are Kali-host file-management examples, not target enumeration commands.

## Interpretation

- Refresh `locate`'s index before searching when files may have changed; `which` checks executable resolution in the current shell; `find` evaluates the live tree and can run a command on each match.
- Narrow `find` to the likely directory first. Use `/` only for a justified whole-system search, and expect permission warnings.
- `-exec file {} \;` passes each matched path to `file`; `{}` is replaced by the path and `\;` terminates the action.

## Exam workflow

1. To locate a Windows utility on Kali, refresh the file database, then search for the exact filename.
2. To see whether a Linux command is runnable from the current shell, query `$PATH` with `which`.
3. If the index is stale or you need file metadata, search the live likely directory with `find`; broaden to `/` only if necessary.
4. Inspect the located file's path/type before using it; locating a file does not establish suitability or permission.

## Commands
**Master command sheet:** [master command sheet](149%20-%20PEN-200%20%E2%80%94%20Master%20Command%20Sheet.md).

Use these examples to locate the exact course utilities on the local Kali host.

```bash
updatedb
locate sbd.exe
which sbd
find / -name 'sbd*' -exec file {} \;
```

`updatedb` may require root privileges on the installed release. `locate` searches the index, `which sbd` checks the shell's executable path, and `find` searches live files and reports each match's type. The video uses `/`; prefer `/usr/share` or another narrow starting directory when that answers the question with less output.


## References

- [Current OSCP+ Exam Guide](https://help.offsec.com/hc/en-us/articles/360040165632-OSCP-Exam-Guide)

[← Introduction](001%20-%20Introduction%20%E2%80%94%20OSCP%20Study%20Summary.md) · [↑ Summary index](README.md) · [Docs home](../README.md) · [Services in Kali →](003%20-%20Services%20in%20Kali%20%E2%80%94%20OSCP%20Study%20Summary.md)
