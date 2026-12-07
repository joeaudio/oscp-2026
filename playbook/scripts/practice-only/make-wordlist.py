#!/usr/bin/env python3
"""Build a small offline candidate list from private practice-lab notes."""

import argparse
from datetime import datetime, timezone
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[3]
MAX_CANDIDATES = 20_000


def candidates(facts, suffixes=()):
    result = set()
    for raw in facts:
        word = raw.strip()
        if not word or word.startswith("#"):
            continue
        if len(word) > 128:
            continue
        forms = {word, word.lower(), word.upper(), word.title()}
        result.update(forms)
        for suffix in suffixes:
            suffix = suffix.strip()
            if suffix and len(suffix) <= 16:
                result.update(form + suffix for form in forms)
        if len(result) > MAX_CANDIDATES:
            raise ValueError(f"candidate limit exceeded ({MAX_CANDIDATES})")
    return sorted(result)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("host_label", help="private work target label")
    args = parser.parse_args()
    if not re.fullmatch(r"[A-Za-z0-9_-]+", args.host_label):
        parser.error("host label may contain letters, digits, underscore, hyphen")
    folder = ROOT / "work" / "targets" / args.host_label / "02-enumeration" / "credentials"
    facts_file = folder / "facts.txt"
    suffix_file = folder / "suffixes.txt"
    if not facts_file.is_file():
        print(f"Create a private one-item-per-line file: {facts_file}", file=sys.stderr)
        return 2
    suffixes = suffix_file.read_text(encoding="utf-8").splitlines() if suffix_file.exists() else []
    try:
        words = candidates(facts_file.read_text(encoding="utf-8").splitlines(), suffixes)
    except (OSError, UnicodeError, ValueError) as exc:
        print(f"make-wordlist: {exc}", file=sys.stderr)
        return 2
    stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    output = folder / f"candidates-{stamp}.txt"
    folder.mkdir(parents=True, exist_ok=True)
    output.write_text("\n".join(words) + "\n", encoding="utf-8")
    output.chmod(0o600)
    print(f"Wrote {len(words)} offline candidates to {output}; no login tests were run.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
