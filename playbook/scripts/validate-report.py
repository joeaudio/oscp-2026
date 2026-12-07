#!/usr/bin/env python3
"""Check a private report draft for template prompts and broken local images."""

from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[2]
REQUIRED = (
    "Assessment details",
    "Executive summary",
    "Scope and approach",
    "Methodology",
    "Host findings",
    "Proof",
    "Closeout and limitations",
)
PLACEHOLDER = re.compile(r"\[[A-Z][A-Z0-9 _./-]{1,}\]")
IMAGE = re.compile(r"!\[[^\]]*\]\(([^)]+)\)")


def validate(path: Path):
    errors = []
    try:
        content = path.read_text(encoding="utf-8")
    except (OSError, UnicodeError) as exc:
        return [f"cannot read report: {exc}"]
    for heading in REQUIRED:
        if not re.search(rf"^#{{1,6}}\s+.*{re.escape(heading)}", content, re.I | re.M):
            errors.append(f"missing required section: {heading}")
    prompts = sorted(set(PLACEHOLDER.findall(content)))
    if prompts:
        errors.append("replace template prompts: " + ", ".join(prompts))
    images = IMAGE.findall(content)
    if not images:
        errors.append("no evidence or diagram images are linked")
    for image in images:
        if image.startswith(("http://", "https://", "data:")):
            continue
        candidate = (path.parent / image).resolve()
        if not candidate.is_file():
            fallback = ROOT / "playbook" / "assets" / Path(image).name
            if not fallback.is_file():
                errors.append(f"missing local image: {image}")
        if "proof-placeholder" in image:
            errors.append("replace the generic proof placeholder with the required unaltered screenshot")
    return errors


def main():
    if len(sys.argv) != 2 or not re.fullmatch(r"[A-Za-z0-9_-]+", sys.argv[1]):
        print("Usage: validate-report.py EXAM-WORKSPACE-LABEL", file=sys.stderr)
        return 2
    report = ROOT / "work" / "exams" / sys.argv[1] / "10-report" / "report.md"
    errors = validate(report)
    if errors:
        print("Report preflight needs attention:")
        for error in errors:
            print(f"- {error}")
        return 1
    print("Report preflight passed. Manually verify commands, proof screenshot context, and claims against raw evidence.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
