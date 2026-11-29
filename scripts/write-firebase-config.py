#!/usr/bin/env python3
"""Write config.json for the seating planner.

Reads config.example.json and sets apiKey from FIREBASE_API_KEY.
If that variable is empty, writes JSON null so shared save stays off.
Never prints the key.
"""
import json
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def main() -> int:
    key = os.environ.get("FIREBASE_API_KEY", "").strip()
    dest = ROOT / "config.json"
    if not key or key.upper().startswith("YOUR_"):
        dest.write_text("null\n", encoding="utf-8")
        print(
            "FIREBASE_API_KEY is not set; wrote config.json as null (shared save off).",
            file=sys.stderr,
        )
        return 0
    example_path = ROOT / "config.example.json"
    try:
        example = json.loads(example_path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as err:
        print(f"Could not read {example_path.name}: {err}", file=sys.stderr)
        return 1
    if not isinstance(example, dict):
        print("config.example.json must be a JSON object.", file=sys.stderr)
        return 1
    example["apiKey"] = key
    dest.write_text(json.dumps(example, indent=2) + "\n", encoding="utf-8")
    print("Wrote config.json with the API key from FIREBASE_API_KEY.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
