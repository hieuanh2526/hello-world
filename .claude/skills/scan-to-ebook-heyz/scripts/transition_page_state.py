#!/usr/bin/env python3
import argparse
import json
import os
from datetime import datetime, timezone
from pathlib import Path

try:
    from .state_machine import ALL_STATES, assert_transition
except ImportError:
    from state_machine import ALL_STATES, assert_transition


def atomic_write(path: Path, payload: dict) -> None:
    tmp = path.with_suffix(path.suffix + ".tmp")
    tmp.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    os.replace(tmp, path)


def main():
    ap = argparse.ArgumentParser(description="Guard and apply a page production state transition.")
    ap.add_argument("record", type=Path)
    ap.add_argument("target", choices=ALL_STATES)
    ap.add_argument("--note", default="")
    args = ap.parse_args()

    data = json.loads(args.record.read_text(encoding="utf-8"))
    current = data.get("status")
    assert_transition(current, args.target)
    data["status"] = args.target
    data.setdefault("state_history", []).append({
        "state": args.target,
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "note": args.note,
    })
    if args.target == "QA_PASS":
        data["qa_status"] = "PASS"
    elif args.target in {"REVIEW", "CONFLICT"}:
        data["qa_status"] = "REVIEW"
    elif args.target == "BLOCKED":
        data["qa_status"] = "BLOCKED"
    atomic_write(args.record, data)
    print(f"{args.record}: {current} -> {args.target}")


if __name__ == "__main__":
    main()
