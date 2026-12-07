#!/usr/bin/env python3
"""Review changed, staged, and untracked non-ignored files for common leaks."""

import ipaddress
import re
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BLOCKED_PARTS = {"work", "private", "external", "scan_results", "targets", "evidence", "vpn", "downloads"}
BLOCKED_SUFFIXES = {".ovpn", ".pcap", ".pcapng", ".iso", ".zip", ".7z", ".pem", ".key", ".pdf"}
SAFE_PNGS = {"workflow.png", "ad-chain.png", "proof-placeholder.png"}
SAFE_PNG_PATHS = {f"playbook/assets/{item}" for item in SAFE_PNGS} | {
    "docs/assets/enoodle-logo.png",
}
IPV4 = re.compile(rb"(?<![\w.])(?:\d{1,3}\.){3}\d{1,3}(?![\w.])")
DOC_RANGES = tuple(ipaddress.ip_network(value) for value in ("192.0.2.0/24", "198.51.100.0/24", "203.0.113.0/24"))
TOKEN_PATTERNS = (
    re.compile(rb"(?:ghp_|github_pat_)[A-Za-z0-9_]{20,}"),
    re.compile(rb"\bAKIA[0-9A-Z]{16}\b"),
    re.compile(rb"\bsk-[A-Za-z0-9]{20,}\b"),
    re.compile(rb'"auths"\s*:\s*\{'),
)


def problem(path, data):
    name = Path(path)
    if "raw-transcript" in name.parts:
        return "raw transcript path"
    if BLOCKED_PARTS.intersection(name.parts) or name.suffix.lower() in BLOCKED_SUFFIXES:
        return "private or generated-data path"
    if "pull-secret" in name.name.lower() or name.name.lower() == "auth.json":
        return "credential filename"
    if len(data) > 1_000_000:
        return "file larger than 1 MB"
    if name.suffix.lower() == ".png":
        if name.as_posix() in SAFE_PNG_PATHS and data.startswith(b"\x89PNG\r\n\x1a\n"):
            return None
        return "unapproved binary image"
    if b"\x00" in data:
        return "binary file"
    if any(b"-----BEGIN " + kind + b"PRIVATE KEY-----" in data
           for kind in (b"", b"RSA ", b"EC ", b"OPENSSH ")):
        return "private key block"
    if any(pattern.search(data) for pattern in TOKEN_PATTERNS):
        return "credential-like content"
    for match in IPV4.finditer(data):
        try:
            address = ipaddress.ip_address(match.group().decode("ascii"))
        except ValueError:
            continue
        if address.is_loopback or address.is_unspecified or any(address in network for network in DOC_RANGES):
            continue
        return "non-documentation IPv4 address"
    return None


def changed_paths():
    committed_diff = subprocess.check_output(
        ["git", "diff", "HEAD", "--name-only", "--diff-filter=ACM", "-z"], cwd=ROOT
    ).split(b"\x00")
    untracked = subprocess.check_output(
        ["git", "ls-files", "--others", "--exclude-standard", "-z"], cwd=ROOT
    ).split(b"\x00")
    return sorted({p for p in (*committed_diff, *untracked) if p})


def main():
    failures = []
    checked = 0
    for raw in changed_paths():
        path = raw.decode("utf-8", "surrogateescape")
        file = ROOT / path
        if not file.exists():
            continue
        if file.is_symlink():
            failures.append((path, "symlink"))
            continue
        issue = problem(path, file.read_bytes())
        checked += 1
        if issue:
            failures.append((path, issue))
    for path, issue in failures:
        print(f"BLOCKED {path}: {issue}")
    if failures:
        raise SystemExit(1)
    print(f"Public-content guard passed for {checked} changed/untracked files; review the full diff manually.")


if __name__ == "__main__":
    main()
