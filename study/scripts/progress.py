#!/usr/bin/env python3
"""Track the local 90-day study calendar without external dependencies."""

from __future__ import annotations

import argparse
import json
import re
import sys
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
PLAN = ROOT / "study" / "04-90-day-calendar.md"
PRIVATE = ROOT / "work" / "study-progress"
DAY_RE = re.compile(r"^-\s+\[([ xX])\]\s+\*\*Day\s+(\d{2})\s+—\s+(.+?)\*\*")


def parse_days(plan_path: Path) -> list[dict[str, object]]:
    days = []
    for line in plan_path.read_text(encoding="utf-8").splitlines():
        match = DAY_RE.match(line)
        if match:
            days.append({"done": match.group(1).lower() == "x", "number": int(match.group(2)), "title": match.group(3)})
    expected = list(range(1, 91))
    actual = [int(day["number"]) for day in days]
    if actual != expected:
        raise ValueError(f"Calendar must contain Day 01 through Day 90 exactly once; found {len(actual)} daily entries.")
    return days


def day_dir(progress_dir: Path, day: int) -> Path:
    return progress_dir / f"day-{day:02d}"


def start_day(plan_path: Path, progress_dir: Path, day: int, now: datetime | None = None) -> Path:
    days = parse_days(plan_path)
    if not 1 <= day <= len(days):
        raise ValueError("Day must be between 1 and 90.")
    folder = day_dir(progress_dir, day)
    if folder.is_symlink():
        raise ValueError(f"Refusing to follow symlink: {folder}")
    folder.mkdir(parents=True, exist_ok=True)
    note = folder / "session.md"
    if note.exists():
        raise FileExistsError(f"Session note already exists: {note}")
    timestamp = (now or datetime.now().astimezone()).isoformat(timespec="minutes")
    title = str(days[day - 1]["title"])
    note.write_text(
        f"# Day {day:02d} session — {title}\n\n"
        f"Started: {timestamp}\n\n"
        "Minutes studied (optional; otherwise elapsed time is used at completion):\n\n"
        "## Quiz responses\n\n"
        "Tick exactly one choice per question after answering without notes:\n\n"
        "- Q1:\n  - [ ] A\n  - [ ] B\n  - [ ] C\n  - [ ] D\n"
        "- Q2:\n  - [ ] A\n  - [ ] B\n  - [ ] C\n  - [ ] D\n"
        "- Q3:\n  - [ ] A\n  - [ ] B\n  - [ ] C\n  - [ ] D\n"
        "- Q4:\n  - [ ] A\n  - [ ] B\n  - [ ] C\n  - [ ] D\n"
        "- Q5:\n  - [ ] A\n  - [ ] B\n  - [ ] C\n  - [ ] D\n\n"
        "Quiz score out of 5: ____ / 5\n\n"
        "## Study status\n\n"
        "Tick the status that matches your practical performance:\n\n"
        "- [ ] solid\n- [ ] struggled\n- [ ] needs-work\n\n"
        "What I observed or practiced:\n\n"
        "What I learned:\n\n"
        "What I need to repeat:\n\n"
        "Private evidence paths (no passwords, hashes, flags, or exam data):\n",
        encoding="utf-8",
    )
    history = load_history(progress_dir)
    history.setdefault(str(day), {})["started_at"] = timestamp
    save_history(progress_dir, history)
    return note


def load_history(progress_dir: Path) -> dict[str, dict[str, object]]:
    path = progress_dir / "completions.json"
    if path.is_symlink():
        raise ValueError(f"Refusing to follow symlink: {path}")
    if not path.exists():
        return {}
    raw = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(raw, dict):
        raise ValueError(f"Invalid progress file: {path}")
    return raw


def save_history(progress_dir: Path, history: dict[str, dict[str, object]]) -> None:
    progress_dir.mkdir(parents=True, exist_ok=True)
    path = progress_dir / "completions.json"
    tmp = path.with_suffix(".json.tmp")
    tmp.write_text(json.dumps(history, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    tmp.replace(path)


def complete_day(
    plan_path: Path,
    progress_dir: Path,
    day: int,
    now: datetime | None = None,
    minutes: int | None = None,
    quiz_score: int | None = None,
    status: str | None = None,
) -> None:
    days = parse_days(plan_path)
    if not 1 <= day <= len(days):
        raise ValueError("Day must be between 1 and 90.")
    if minutes is not None and not 1 <= minutes <= 1440:
        raise ValueError("Minutes must be between 1 and 1440.")
    if quiz_score is not None and quiz_score not in range(0, 6):
        raise ValueError("This calendar has five questions per day; quiz score must be 0 through 5.")
    if status is not None and status not in {"solid", "struggled", "needs-work"}:
        raise ValueError("Status must be solid, struggled, or needs-work.")

    lines = plan_path.read_text(encoding="utf-8").splitlines(keepends=True)
    found = False
    for index, line in enumerate(lines):
        match = DAY_RE.match(line.rstrip("\n"))
        if match and int(match.group(2)) == day:
            lines[index] = re.sub(r"^(\s*-\s+)\[[ xX]\]", r"\1[x]", line, count=1)
            found = True
            break
    if not found:
        raise ValueError(f"Day {day:02d} was not found in {plan_path}")
    plan_path.write_text("".join(lines), encoding="utf-8")

    history = load_history(progress_dir)
    entry = history.setdefault(str(day), {})
    completed_at = (now or datetime.now().astimezone()).isoformat(timespec="minutes")
    entry.setdefault("completed_at", completed_at)
    started_at = entry.get("started_at")
    if minutes is not None:
        entry["minutes"] = minutes
    elif started_at:
        try:
            elapsed = (datetime.fromisoformat(completed_at) - datetime.fromisoformat(str(started_at))).total_seconds()
            entry["minutes"] = max(1, min(1440, round(elapsed / 60)))
        except ValueError:
            pass
    if quiz_score is not None:
        entry["quiz_score"] = quiz_score
    if status is not None:
        entry["status"] = status
    save_history(progress_dir, history)


def folder_activity(progress_dir: Path, day: int) -> tuple[int, str]:
    folder = day_dir(progress_dir, day)
    if not folder.is_dir() or folder.is_symlink():
        return 0, "not started"
    files = [item for item in folder.rglob("*") if item.is_file() and not item.is_symlink() and item.name != "session.md"]
    latest = max((item.stat().st_mtime for item in files), default=folder.stat().st_mtime)
    last = datetime.fromtimestamp(latest).astimezone().strftime("%Y-%m-%d %H:%M")
    return len(files), last


def build_report(plan_path: Path, progress_dir: Path, now: datetime | None = None) -> str:
    days = parse_days(plan_path)
    history = load_history(progress_dir)
    completed = [int(day["number"]) for day in days if day["done"]]
    next_day = next((int(day["number"]) for day in days if not day["done"]), None)

    longest = current = run = 0
    previous = 0
    for number in completed:
        run = run + 1 if number == previous + 1 else 1
        longest = max(longest, run)
        previous = number
    if completed:
        current = 1
        for left, right in zip(reversed(completed[:-1]), reversed(completed[1:])):
            if right == left + 1:
                current += 1
            else:
                break

    minutes_total = sum(int(item.get("minutes", 0)) for item in history.values())
    quiz_scores = [int(item["quiz_score"]) for item in history.values() if "quiz_score" in item]
    flagged = sorted(
        (int(day), str(item["status"]))
        for day, item in history.items()
        if item.get("status") in {"struggled", "needs-work"}
    )
    checked_pct = len(completed) / 90 * 100
    timestamp = (now or datetime.now().astimezone()).isoformat(timespec="minutes")
    lines = [
        "# 90-day study progress report",
        "",
        f"Generated: {timestamp}",
        "",
        f"- **Calendar:** {len(completed)}/90 days checked ({checked_pct:.1f}%).",
        f"- **Consecutive plan-day run:** {current} current; {longest} longest.",
        f"- **Recorded study time:** {minutes_total // 60} h {minutes_total % 60:02d} min.",
        f"- **Quiz results:** {sum(quiz_scores)}/{5 * len(quiz_scores)} correct across {len(quiz_scores)} recorded days ({sum(quiz_scores) / len(quiz_scores):.1f}/5 average)." if quiz_scores else "- **Quiz results:** none recorded yet.",
        f"- **Flagged for review:** {', '.join(f'[Day {day:02d}](../../study/04-90-day-calendar.md#day-{day:02d}) ({status}; [quiz](../../study/05-daily-quiz.md#day-{day:02d}), [answers](../../study/06-quiz-answers.md#day-{day:02d}))' for day, status in flagged)}." if flagged else "- **Flagged for review:** none recorded.",
        f"- **Next day:** Day {next_day:02d}." if next_day else "- **Next day:** all 90 checkboxes are complete.",
        "",
        "## Work-directory activity",
        "",
        "Counts cover only files under `work/study-progress/day-NN/`; file contents and names are not included.",
        "",
        "| Day | Calendar | Extra files | Latest activity |",
        "| ---: | :---: | ---: | --- |",
    ]
    for day in days:
        number = int(day["number"])
        count, last = folder_activity(progress_dir, number)
        status = "checked" if day["done"] else "open"
        lines.append(f"| {number:02d} | {status} | {count} | {last} |")
    lines.extend(
        [
            "",
            "## Keep going",
            "",
            "A checked day records work completed; it does not prove mastery. Repeat missed questions and flagged topics, use the readiness rubric, and carry open tasks forward. A missed date does not erase progress.",
            "",
        ]
    )
    return "\n".join(lines)


def write_report(plan_path: Path, progress_dir: Path, now: datetime | None = None) -> Path:
    report = build_report(plan_path, progress_dir, now)
    progress_dir.mkdir(parents=True, exist_ok=True)
    path = progress_dir / "progress-report.md"
    path.write_text(report, encoding="utf-8")
    return path


def main() -> int:
    parser = argparse.ArgumentParser(description="Track the local 90-day study calendar and private work activity.")
    if not PRIVATE.resolve().is_relative_to(ROOT.resolve()):
        parser.error("work/study-progress resolves outside the repository; refusing to read or write there")
    commands = parser.add_subparsers(dest="action", required=True)
    for name, help_text in (("start", "create a private session note"), ("complete", "check a day and record completion")):
        sub = commands.add_parser(name, help=help_text)
        sub.add_argument("day", type=int, help="calendar day, 1-90")
        if name == "complete":
            sub.add_argument("--minutes", type=int, help="studied minutes; otherwise elapsed time from start is used")
            sub.add_argument("--quiz-score", type=int, choices=range(0, 6), required=True, help="daily quiz result, 0 through 5")
            sub.add_argument("--status", choices=("solid", "struggled", "needs-work"), required=True, help="study status for review reporting")
    commands.add_parser("report", help="write and print the private progress report")
    args = parser.parse_args()

    try:
        if args.action == "start":
            path = start_day(PLAN, PRIVATE, args.day)
            print(f"Started Day {args.day:02d}. Private session note: {path.relative_to(ROOT)}")
        elif args.action == "complete":
            complete_day(PLAN, PRIVATE, args.day, minutes=args.minutes, quiz_score=args.quiz_score, status=args.status)
            print(f"Day {args.day:02d} checked. Private progress history: {(PRIVATE / 'completions.json').relative_to(ROOT)}")
        else:
            path = write_report(PLAN, PRIVATE)
            print(path.read_text(encoding="utf-8"), end="")
            print(f"\nSaved private report: {path.relative_to(ROOT)}")
    except (OSError, ValueError, json.JSONDecodeError) as error:
        print(f"Progress tracker error: {error}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
