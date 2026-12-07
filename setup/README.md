# Local setup

![Setup pixel-art banner](../docs/assets/banners/setup-README.svg)

[← Documentation](../docs/README.md) · [Home](../README.md) · [Next: Tests →](../tests/README.md)

## Contents

- [Install required tools](#install-required-tools)
- [Install optional practice tools](#install-optional-practice-tools)
- [Verification](#verification)
- [Local practice](#local-practice)

## Install required tools

The `core` profile installs the small Kali/Debian tool set used by the local lab, report rendering, and core playbook examples. It does not download third-party payloads or install the lab-only tools listed in the manifest.

```bash
bash setup/install.sh --profile core
```

## Install optional practice tools

For optional practice tools, review the package list first, then request the `extended` profile:

```bash
bash setup/install.sh --profile extended --dry-run
bash setup/install.sh --profile extended
```

The installer shows the selected packages and asks before installing. It uses APT only; the extended profile includes the packaged Python Nmap module. It does not clone repositories, download standalone binaries, modify shell startup files, create services, or run scans. Existing third-party checkouts under `external/` are local-only and left untouched.

[`tools.tsv`](tools.tsv) is the tool/package inventory used by both installation and the read-only version checker. `core`, `optional`, `lab-only`, and `remote` are availability categories, not OffSec permissions. A present or up-to-date tool is not automatically approved for exam use. Check the playbook's tool notes and the live guide before using a feature.

## Verification

```bash
bash setup/verify.sh
```

This runs the complete offline test suite, report workflow test, and PDF conversion. `apt-cache` results are only as current as the local APT lists; the checker does not refresh them. Optional package updates and missing optional tools are reported as warnings. The extended profile includes SecLists, a large wordlist collection; check available disk space and use `--dry-run` before selecting it.

## Local practice

```bash
python3 labs/web/app.py
```

The lab binds only to `127.0.0.1:8765`. Use a browser or `curl` from the same machine and stop it with Ctrl-C. It stores no real credentials and must not be exposed to another network.

For condensed study notes, see [the public summary index](../docs/summaries/README.md); raw transcript files remain local and Git-ignored. For private host workspaces and evidence handling, read the [playbook quick start](../playbook/README.md).

[← Documentation](../docs/README.md) · [Home](../README.md) · [Next: Tests →](../tests/README.md)
