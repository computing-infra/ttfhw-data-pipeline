#!/usr/bin/env python3
"""Validate contract fixtures against the matching JSON schemas."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

from jsonschema import Draft202012Validator, FormatChecker


REPO_ROOT = Path(__file__).resolve().parents[1]
SCHEMA_DIR = REPO_ROOT / "schemas"
FIXTURE_DIR = REPO_ROOT / "fixtures" / "contracts" / "valid"

FIXTURE_TO_SCHEMA = {
    "artifact-ref.v1.json": "artifact-ref.v1.schema.json",
    "run-spec.v1.json": "run-spec.v1.schema.json",
    "step-result.v1.json": "step-result.v1.schema.json",
    "run-report.v1.json": "run-report.v1.schema.json",
    "dashboard-index.v1.json": "dashboard-index.v1.schema.json",
}


def load_json(path: Path) -> object:
    with path.open(encoding="utf-8") as handle:
        return json.load(handle)


def validate_fixture(fixture_path: Path) -> list[str]:
    schema_name = FIXTURE_TO_SCHEMA.get(fixture_path.name)
    if schema_name is None:
        return [f"{fixture_path}: no schema mapping for fixture"]

    schema_path = SCHEMA_DIR / schema_name
    schema = load_json(schema_path)
    fixture = load_json(fixture_path)

    validator = Draft202012Validator(schema, format_checker=FormatChecker())
    errors = sorted(validator.iter_errors(fixture), key=lambda error: list(error.path))

    messages: list[str] = []
    for error in errors:
        location = ".".join(str(part) for part in error.path) or "<root>"
        messages.append(f"{fixture_path}: {location}: {error.message}")
    return messages


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "fixtures",
        nargs="*",
        type=Path,
        help="Specific fixture files to validate. Defaults to all contract fixtures.",
    )
    args = parser.parse_args(argv)

    fixtures = args.fixtures or sorted(FIXTURE_DIR.glob("*.json"))
    failures: list[str] = []
    for fixture in fixtures:
        if not fixture.exists() or fixture.is_dir():
            continue
        failures.extend(validate_fixture(fixture))

    if failures:
        for failure in failures:
            print(failure)
        return 1

    print(f"Validated {len(fixtures)} contract fixture(s).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
