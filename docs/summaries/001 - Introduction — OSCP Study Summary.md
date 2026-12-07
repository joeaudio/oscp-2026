---
title: "Introduction — OSCP Study Summary"
clip: pwk-001
tags:
  - oscp/pwk-video
  - oscp/introduction
---
# Introduction — OSCP Study Summary

[← Welcome](000%20-%20Welcome%20%E2%80%94%20Course%20Structure%20and%20Study%20Approach.md) · [↑ Summary index](README.md) · [Docs home](../README.md) · [Finding Files →](002%20-%20Finding%20Files%20%E2%80%94%20OSCP%20Study%20Summary.md)

**Search tags:** #oscp/clip/pwk-001 #oscp/introduction

## Contents

- [Summary](#summary)
- [Interpretation](#interpretation)
- [Exam workflow](#exam-workflow)
- [Commands](#commands)
- [References](#references)

## Summary

- Use Kali's application categories to discover candidate tools, then select one based on the evidence question—not because it appears in the menu.
- Confirm the tool is installed, read its help/manual, and check current assessment rules before use. A menu label is a discovery aid, not an approval or a complete workflow.
- Keep exact commands and interpretation with the relevant topic page in the [[02 - Global Tool Appendix|tool appendix]].

## Interpretation

- Start with the task (for example, identify open ports), then browse the matching Kali category to find candidate utilities.
- Verify the executable and inspect its own help or manual; menu descriptions may be brief, and the installed version may differ from old course examples.
- Check the current exam guide and target scope before running any tool. The menu helps with discovery, not authorization.
- Store reusable syntax and output interpretation on the corresponding topic page so you can retrieve the exact command during practice.

## Exam workflow

1. **Name the task first.** For an authorized host-discovery task, browse Kali's information-gathering category and identify a candidate such as Nmap.
2. **Confirm availability and syntax:**

   ```bash
   command -v nmap
   nmap --help
   ```

A returned path shows the shell can locate the executable; the help output shows syntax for the installed version. Neither result establishes permission to use it against a target.

3. **Check scope and current rules**, then follow the relevant topic workflow (such as [[34 - Nmap|Nmap]]) rather than improvising from the menu description.
4. **Record the chosen tool and reason** with the command, output, and next step in the relevant topic note.

## Commands
**Master command sheet:** [master command sheet](149%20-%20PEN-200%20%E2%80%94%20Master%20Command%20Sheet.md).

The clip demonstrates menu navigation only. These supplemental checks use Nmap as a concrete example; they do not scan a target.

```bash
command -v nmap
nmap --help
man nmap
```

`command -v` reports the executable found through the current shell's search path. `--help` prints a quick option list; `man nmap` opens the installed manual. Use the topic-specific study note for a scoped command and interpretation.


## References

- [BOK](https://help.offsec.com/hc/en-us/articles/38543335188756-OSCP-Body-of-knowledge)
- [Current OSCP+ Exam Guide](https://help.offsec.com/hc/en-us/articles/360040165632-OSCP-Exam-Guide)

[← Welcome](000%20-%20Welcome%20%E2%80%94%20Course%20Structure%20and%20Study%20Approach.md) · [↑ Summary index](README.md) · [Docs home](../README.md) · [Finding Files →](002%20-%20Finding%20Files%20%E2%80%94%20OSCP%20Study%20Summary.md)
