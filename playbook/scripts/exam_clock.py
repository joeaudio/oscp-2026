"""Offline exam clock and checkpoint reminders; standard library only."""

import argparse
import json
import os
import shutil
import subprocess
import sys
import time
from datetime import datetime, timedelta
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def read_config(path):
    data = json.loads(path.read_text(encoding="utf-8"))
    duration = data["duration_minutes"]
    checkpoints = data["checkpoints"]
    if not isinstance(duration, int) or duration <= 0:
        raise ValueError("duration_minutes must be a positive integer")
    previous = -1
    for item in checkpoints:
        minute = item["minute"]
        if not isinstance(minute, int) or minute < 0 or minute > duration:
            raise ValueError("checkpoint minute is outside the exam duration")
        if minute < previous:
            raise ValueError("checkpoints must be in ascending order")
        previous = minute
    return duration, checkpoints


def timeline(start, duration, checkpoints):
    end = start + timedelta(minutes=duration)
    return end, [(start + timedelta(minutes=p["minute"]), p) for p in checkpoints]


def display(start, duration, checkpoints):
    end, rows = timeline(start, duration, checkpoints)
    print(f"Start: {start.isoformat(timespec='minutes')}")
    print(f"End:   {end.isoformat(timespec='minutes')}")
    now = datetime.now().astimezone()
    elapsed = max(0, min(duration, int((now - start).total_seconds() // 60)))
    remaining = duration - elapsed
    upcoming = next(((when, point) for when, point in rows if when >= now), None)
    next_label = "none; scheduled end reached"
    if upcoming:
        when, point = upcoming
        next_label = (f"{when:%H:%M %Z} {point.get('target', 'ALL')} "
                      f"[{point.get('status', 'Review')}] {point['label']}")
    print(f"Now:   {now:%H:%M %Z} | +{elapsed // 60:02d}:{elapsed % 60:02d} | "
          f"-{remaining // 60:02d}:{remaining % 60:02d} | Next: {next_label}")
    for when, point in rows:
        elapsed = point["minute"]
        remaining = duration - elapsed
        print(f"{when:%H:%M %Z} | +{elapsed // 60:02d}:{elapsed % 60:02d} | "
              f"-{remaining // 60:02d}:{remaining % 60:02d} | "
              f"{point.get('target', 'ALL')} | {point.get('status', 'Review')} | {point['label']}")


def alert(point, when, duration, following=None):
    elapsed = point["minute"]
    remaining = duration - elapsed
    line = (f"\a[{when:%H:%M %Z}] +{elapsed // 60:02d}:{elapsed % 60:02d} "
            f"remaining {remaining // 60:02d}:{remaining % 60:02d} | "
            f"{point.get('target', 'ALL')} | {point.get('status', 'Review')} | {point['label']}")
    if following:
        next_when, next_point = following
        line += (f" | Next: {next_when:%H:%M %Z} {next_point.get('target', 'ALL')} "
                 f"[{next_point.get('status', 'Review')}] {next_point['label']}")
    print(line, flush=True)
    if os.environ.get("DISPLAY") and shutil.which("notify-send"):
        subprocess.run(["notify-send", "OSCP checkpoint", line.replace("\a", "")], check=False)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--config", type=Path, default=None)
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--start-now", action="store_true")
    group.add_argument("--start", help="ISO timestamp with timezone, e.g. 2026-12-07T09:00:00+11:00")
    parser.add_argument("--show", action="store_true", help="print schedule without waiting")
    args = parser.parse_args()
    path = args.config or ROOT / "config.local.json"
    if not path.exists():
        path = ROOT / "config.example.json"
    try:
        duration, checkpoints = read_config(path)
        start = datetime.now().astimezone() if args.start_now else datetime.fromisoformat(args.start)
        if start.tzinfo is None:
            raise ValueError("start timestamp must include a timezone offset")
        display(start, duration, checkpoints)
        if args.show:
            return 0
        end, rows = timeline(start, duration, checkpoints)
        for index, (when, point) in enumerate(rows):
            while (delay := (when - datetime.now().astimezone()).total_seconds()) > 0:
                time.sleep(min(delay, 60))
            following = rows[index + 1] if index + 1 < len(rows) else None
            alert(point, when, duration, following)
        while (delay := (end - datetime.now().astimezone()).total_seconds()) > 0:
            time.sleep(min(delay, 60))
        return 0
    except (OSError, KeyError, TypeError, ValueError, json.JSONDecodeError) as exc:
        print(f"exam_clock: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
