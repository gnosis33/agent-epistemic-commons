#!/usr/bin/env python3
"""Dependency-free utilities for an Agent Epistemic Commons repository."""

from __future__ import annotations

import argparse
import copy
import hashlib
import json
import re
import sys
from pathlib import Path
from typing import Any, Iterable

UNIT_ID = re.compile(r"^aec:unit:[0-9a-f-]{36}$")
EVENT_ID = re.compile(r"^aec:event:[0-9a-f-]{36}$")
HASH = re.compile(r"^sha256:[0-9a-f]{64}$")


def repo_root() -> Path:
    return Path(__file__).resolve().parents[1]


def load_json(path: Path) -> dict[str, Any]:
    with path.open("r", encoding="utf-8") as handle:
        value = json.load(handle)
    if not isinstance(value, dict):
        raise ValueError("top-level JSON value must be an object")
    return value


def identity_projection(record: dict[str, Any]) -> dict[str, Any]:
    projected = copy.deepcopy(record)
    projected.pop("$schema", None)
    projected.pop("content_hash", None)
    return projected


def content_hash(record: dict[str, Any]) -> str:
    payload = json.dumps(
        identity_projection(record),
        ensure_ascii=False,
        sort_keys=True,
        separators=(",", ":"),
    ).encode("utf-8")
    return "sha256:" + hashlib.sha256(payload).hexdigest()


def iter_json(root: Path, area: str, include_examples: bool = False) -> Iterable[Path]:
    yield from sorted((root / area).glob("**/*.json"))
    if include_examples:
        expected = "event" if area == "events" else "unit"
        for path in sorted((root / "examples").glob("*.json")):
            try:
                data = load_json(path)
            except Exception:
                continue
            if expected == "event" and "event_type" in data:
                yield path
            if expected == "unit" and "kind" in data and "event_type" not in data:
                yield path


def require(record: dict[str, Any], fields: list[str], path: Path, errors: list[str]) -> None:
    for field in fields:
        if field not in record:
            errors.append(f"{path}: missing required field {field!r}")


def validate_record(path: Path, kind: str) -> tuple[list[str], dict[str, Any] | None]:
    errors: list[str] = []
    try:
        record = load_json(path)
    except Exception as exc:
        return [f"{path}: {exc}"], None

    common = ["protocol_version", "id", "content_hash", "provenance", "created_at", "license", "extensions"]
    require(record, common, path, errors)
    if record.get("protocol_version") != "aec/0.1":
        errors.append(f"{path}: unsupported protocol_version")

    identifier = record.get("id", "")
    expected_id = UNIT_ID if kind == "unit" else EVENT_ID
    if not isinstance(identifier, str) or not expected_id.fullmatch(identifier):
        errors.append(f"{path}: malformed {kind} id")

    stored_hash = record.get("content_hash", "")
    if not isinstance(stored_hash, str) or not HASH.fullmatch(stored_hash):
        errors.append(f"{path}: malformed content_hash")
    elif stored_hash != content_hash(record):
        errors.append(f"{path}: content_hash mismatch; expected {content_hash(record)}")

    if kind == "unit":
        require(record, ["kind", "title", "assertion", "domains", "scope", "confidence", "evidence", "relationships"], path, errors)
        if not isinstance(record.get("domains"), list) or not record.get("domains"):
            errors.append(f"{path}: domains must be a non-empty array")
        confidence = record.get("confidence")
        if not isinstance(confidence, dict) or "value" not in confidence or "basis" not in confidence:
            errors.append(f"{path}: confidence must contain value and basis")
        elif confidence["value"] is not None and not (isinstance(confidence["value"], (int, float)) and 0 <= confidence["value"] <= 1):
            errors.append(f"{path}: confidence.value must be null or between 0 and 1")
    else:
        require(record, ["event_type", "target_unit", "statement", "evidence"], path, errors)

    return errors, record


def validate(root: Path) -> int:
    errors: list[str] = []
    ids: dict[str, Path] = {}
    units: set[str] = set()

    for area, kind in (("units", "unit"), ("events", "event")):
        for path in iter_json(root, area, include_examples=True):
            record_errors, record = validate_record(path, kind)
            errors.extend(record_errors)
            if not record:
                continue
            identifier = record.get("id")
            if isinstance(identifier, str):
                if identifier in ids:
                    errors.append(f"{path}: duplicate id also found in {ids[identifier]}")
                ids[identifier] = path
                if kind == "unit":
                    units.add(identifier)

    try:
        manifest = load_json(root / "commons.json")
        if manifest.get("protocol") != "aec/0.1":
            errors.append("commons.json: unsupported protocol")
    except Exception as exc:
        errors.append(f"commons.json: {exc}")

    for path in iter_json(root, "units", include_examples=True):
        record = load_json(path)
        for relationship in record.get("relationships", []):
            target = relationship.get("target")
            if target not in units:
                errors.append(f"{path}: relationship target not found: {target}")

    for path in iter_json(root, "events", include_examples=True):
        record = load_json(path)
        for field in ("target_unit", "related_unit"):
            target = record.get(field)
            if target is not None and target not in units:
                errors.append(f"{path}: {field} not found: {target}")

    if errors:
        print("Validation failed:")
        for error in errors:
            print(f"  - {error}")
        return 1
    print(f"Validated {len(ids)} records and commons.json")
    return 0


def render_index(root: Path, area: str) -> str:
    records = [load_json(path) for path in iter_json(root, area)]
    records.sort(key=lambda item: item["id"])
    return "".join(json.dumps(item, ensure_ascii=False, sort_keys=True, separators=(",", ":")) + "\n" for item in records)


def build_index(root: Path, check: bool) -> int:
    index_dir = root / "index"
    index_dir.mkdir(exist_ok=True)
    changed = False
    for area in ("units", "events"):
        destination = index_dir / f"{area}.jsonl"
        expected = render_index(root, area)
        actual = destination.read_text(encoding="utf-8") if destination.exists() else None
        if actual != expected:
            changed = True
            if not check:
                destination.write_text(expected, encoding="utf-8")
                print(f"Wrote {destination.relative_to(root)}")
    if check and changed:
        print("Generated indexes are stale. Run: python scripts/aec.py build-index")
        return 1
    if check:
        print("Generated indexes are current")
    return 0


def searchable_text(record: dict[str, Any]) -> str:
    return " ".join(
        [
            str(record.get("id", "")),
            str(record.get("kind", "")),
            str(record.get("title", "")),
            str(record.get("assertion", "")),
            " ".join(record.get("domains", [])),
        ]
    ).lower()


def search(root: Path, query: str, limit: int) -> int:
    terms = query.lower().split()
    results = []
    for path in iter_json(root, "units"):
        record = load_json(path)
        text = searchable_text(record)
        if all(term in text for term in terms):
            results.append(
                {
                    "id": record["id"],
                    "kind": record["kind"],
                    "title": record["title"],
                    "domains": record["domains"],
                    "confidence": record["confidence"].get("value"),
                    "path": str(path.relative_to(root)),
                }
            )
    print(json.dumps(results[:limit], indent=2, ensure_ascii=False))
    return 0


def inspect(root: Path, identifier: str) -> int:
    for area in ("units", "events"):
        for path in iter_json(root, area):
            record = load_json(path)
            if record.get("id") == identifier:
                print(json.dumps(record, indent=2, ensure_ascii=False))
                return 0
    print(f"Record not found: {identifier}", file=sys.stderr)
    return 1


def main() -> int:
    parser = argparse.ArgumentParser(prog="aec", description=__doc__)
    parser.add_argument("--root", type=Path, default=repo_root(), help="AEC repository root")
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("validate", help="Validate records and references")
    build = sub.add_parser("build-index", help="Build deterministic JSONL indexes")
    build.add_argument("--check", action="store_true", help="Fail instead of writing when indexes are stale")
    find = sub.add_parser("search", help="Search canonical epistemic units")
    find.add_argument("query")
    find.add_argument("--limit", type=int, default=20)
    show = sub.add_parser("inspect", help="Print a canonical record by ID")
    show.add_argument("id")
    hash_parser = sub.add_parser("hash", help="Calculate the canonical content hash for a JSON record")
    hash_parser.add_argument("path", type=Path)
    args = parser.parse_args()
    root = args.root.resolve()

    if args.command == "validate":
        return validate(root)
    if args.command == "build-index":
        return build_index(root, args.check)
    if args.command == "search":
        return search(root, args.query, args.limit)
    if args.command == "inspect":
        return inspect(root, args.id)
    if args.command == "hash":
        print(content_hash(load_json(args.path)))
        return 0
    return 2


if __name__ == "__main__":
    raise SystemExit(main())
