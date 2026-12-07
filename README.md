# OSCP+ study and exam preparation

![OSCP+ Playbook by eNoodle, white pixel-art vector banner](docs/assets/banners/README.svg)

```text
  .---[ ENOODLE // OSCP+ ]--------------------------------.
  |  STUDY  ->  PRACTICE  ->  PROVE  ->  REPORT           |
  '-------------------------------------------------------'
```

[Setup](setup/README.md) · [Tests](tests/README.md) · [Study](study/README.md) · [Docs](docs/README.md) · [Labs](labs/README.md) · [Playbook](playbook/README.md)

## Why another OSCP study guide?

I wanted one repo to plan my study, find commands, keep notes by host, and write the report.

- The [90-day plan](study/01-study-plan.md) shows what to study next. Use the [calendar and quizzes](study/04-90-day-calendar.md) to track what you've done.
- [Stage notes](playbook/stages/README.md) give commands and explain what to record. The [master command sheet](docs/summaries/149%20-%20PEN-200%20%E2%80%94%20Master%20Command%20Sheet.md) is handy for a quick look-up.
- [Host folders](playbook/recipes/README.md) keep findings and evidence together.
- The [workflow](playbook/01-workflow.md) and [checklists](playbook/03-checklists.md) guide you through a host. Have a go in the [practice labs](labs/README.md).
- [Scripts](playbook/scripts/README.md) handle logging and report checks.

## Can't find something or have an idea?

That's a bug or a feature, submit a PR.

## Quick start

On Kali or Debian, clone the repo, install the core packages, then run the offline checks:

```bash
mkdir -p ~/dev
git clone https://github.com/joeaudio/oscp-2026.git ~/dev/oscp-2026
cd ~/dev/oscp-2026
bash setup/install.sh --profile core
bash setup/verify.sh
```

The installer uses APT and asks before installing. Verification uses local test data. See the [setup guide](setup/README.md) and [test guide](tests/README.md).

## Open in Obsidian

Install Obsidian using its [official Linux guide](https://obsidian.md/help/install). In Obsidian, choose **Manage Vaults**, then **Open** beside **Open folder as vault**. Select `~/dev/oscp-2026`.

## Browse the repo

- **Study:** [guide](study/README.md), [lessons](study/lessons/README.md), [references](study/03-references.md).
- **Exam:** [workflow](playbook/01-workflow.md), [checklists](playbook/03-checklists.md), [stages](playbook/stages/README.md), [tools](playbook/tools/README.md), [templates](playbook/templates/README.md), [scripts](playbook/scripts/README.md).
- **Practice:** [labs](labs/README.md), [capstones](labs/capstones/README.md).
- **Docs and setup:** [PEN-200 summaries](docs/summaries/README.md), [setup](setup/README.md), [tests](tests/README.md).

## Exam rules and private data

Use only targets listed in your current OffSec control panel. Keep credentials, target data, flags, screenshots, logs, and reports in Git-ignored folders. Check the current [OSCP Exam Guide](https://help.offsec.com/hc/en-us/articles/360040165632-OSCP-Exam-Guide) before the exam. OffSec prohibits AI chatbot use during the exam and reporting phase. Do not use Codex, ChatGPT, or another AI assistant during either phase.

## Credits and disclaimer

Read the [credits](CREDITS.md) and [disclaimer](DISCLAIMER.md). Good luck with the exam.

---

[![eNoodle logo, visit the eNoodle website](docs/assets/enoodle-footer.svg)](https://enoodle.com.au/)
