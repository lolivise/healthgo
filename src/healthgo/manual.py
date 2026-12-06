"""Manual records (things Garmin never sees), appended to data/manual/<kind>.jsonl."""

from __future__ import annotations

import sys
from datetime import date

from . import config, inbody_check, store

REQUIRED = {
    "inbody": ("date", "weight_kg", "body_fat_pct"),
    "treadmill": ("date", "source"),
    "eating_out": ("date", "description"),
    "bloodwork": ("date", "results"),
    "weight": ("date", "kg"),
    "review": ("date", "week", "verdict", "report"),
    "note": ("date", "text"),
}
FILES = {"review": "reviews", "note": "notes"}


def check_inbody(record: dict) -> list[inbody_check.Result]:
    """Print the consistency report; return the results."""
    results = inbody_check.check(record)
    print(inbody_check.report(results), file=sys.stderr)
    return results


def check_treadmill(record: dict) -> None:
    """Validate a treadmill record and reject a duplicate (same date + start_time + duration_s)."""
    missing = [k for k in REQUIRED["treadmill"] if record.get(k) in (None, "")]
    if missing:
        raise SystemExit(f"treadmill record missing: {', '.join(missing)}")
    date.fromisoformat(record["date"])
    if record.get("segments") is not None and not isinstance(record["segments"], list):
        raise SystemExit("treadmill segments must be a list")
    key = (record["date"], record.get("start_time"), record.get("duration_s"))
    for r in store.read_jsonl(config.MANUAL / "treadmill.jsonl"):
        if (r.get("date"), r.get("start_time"), r.get("duration_s")) == key:
            raise SystemExit(f"duplicate treadmill session {key}; nothing written")


def add(kind: str, record: dict, *, force: bool = False) -> dict:
    missing = [k for k in REQUIRED[kind] if record.get(k) in (None, "")]
    if missing:
        raise SystemExit(f"{kind} record missing: {', '.join(missing)}")
    date.fromisoformat(record["date"])  # validate
    if kind == "treadmill":
        check_treadmill(record)
        record.setdefault("segments", [])
    if kind == "inbody":
        bad = inbody_check.failures(check_inbody(record))
        if bad and not force:
            print(f"inbody scan is internally inconsistent ({len(bad)} failed); nothing written. "
                  "Re-read the numbers, or pass --force to record anyway.", file=sys.stderr)
            raise SystemExit(2)
        if bad:
            record["consistency_override"] = True
            record["failed_checks"] = [r.name for r in bad]
    record.setdefault("recorded_at", config.now().isoformat(timespec="seconds"))
    store.append_jsonl(config.MANUAL / f"{FILES.get(kind, kind)}.jsonl", record)
    return record
