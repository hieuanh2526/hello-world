#!/usr/bin/env python3
import argparse
import json
from pathlib import Path

from jsonschema import Draft202012Validator


def main():
    ap = argparse.ArgumentParser(description="Validate JSON with a Draft 2020-12 schema.")
    ap.add_argument("schema", type=Path)
    ap.add_argument("instance", type=Path)
    args = ap.parse_args()

    schema = json.loads(args.schema.read_text(encoding="utf-8"))
    instance = json.loads(args.instance.read_text(encoding="utf-8"))
    Draft202012Validator.check_schema(schema)
    errors = sorted(Draft202012Validator(schema).iter_errors(instance), key=lambda e: list(e.path))
    if errors:
        for e in errors:
            loc = "/".join(str(x) for x in e.absolute_path) or "<root>"
            print(f"FAIL {loc}: {e.message}")
        raise SystemExit(2)
    print(f"PASS: {args.instance} validates against {args.schema}")


if __name__ == "__main__":
    main()
