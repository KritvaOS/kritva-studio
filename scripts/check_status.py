#!/usr/bin/env python3
"""Validate status/status.json against status/status.schema.json. Stdlib only.

Implements the JSON Schema (Draft 2020-12) keywords the status schema uses:
type, required, properties, additionalProperties, items, const, enum, pattern,
minLength and format "date-time" (asserted, RFC 3339). Annotation keywords
($schema, title, description) are ignored. Any other keyword is reported as
an error, so a schema change can never be skipped silently.

  python3 scripts/check_status.py [STATUS_DIR]   (default: status)
Exit 0 if valid, 1 if not, 2 on a missing or unreadable file.
"""
import json
import re
import sys
from datetime import datetime
from pathlib import Path

ANNOTATIONS = {"$schema", "title", "description"}
SUPPORTED = ANNOTATIONS | {"type", "required", "properties", "additionalProperties", "items",
                           "const", "enum", "pattern", "minLength", "format"}
DATE_TIME = re.compile(r"^\d{4}-\d\d-\d\d[Tt]\d\d:\d\d:\d\d(?:\.\d+)?(?:[Zz]|[+-]\d\d:\d\d)$")


def _is(value, t):
    if t == "object":
        return isinstance(value, dict)
    if t == "array":
        return isinstance(value, list)
    if t == "string":
        return isinstance(value, str)
    if t == "null":
        return value is None
    if t == "boolean":
        return isinstance(value, bool)
    if t == "integer":
        return isinstance(value, int) and not isinstance(value, bool)
    if t == "number":
        return isinstance(value, (int, float)) and not isinstance(value, bool)
    raise ValueError(f"unknown type {t!r}")


def _date_time(s):
    if not DATE_TIME.match(s):
        return False
    try:
        datetime.fromisoformat(s.replace("Z", "+00:00").replace("z", "+00:00").replace("t", "T"))
    except ValueError:
        return False
    return True


def validate(value, schema, path="$"):
    """Return a list of 'path: problem' strings; empty when valid."""
    errs = []
    if not isinstance(schema, dict):
        return [f"{path}: schema must be an object"]
    for k in schema:
        if k not in SUPPORTED:
            errs.append(f"{path}: unsupported schema keyword {k!r}")
    if "type" in schema:
        types = schema["type"] if isinstance(schema["type"], list) else [schema["type"]]
        try:
            ok = any(_is(value, t) for t in types)
        except ValueError as e:
            return errs + [f"{path}: {e}"]
        if not ok:
            return errs + [f"{path}: expected type {' or '.join(types)}, found {type(value).__name__}"]
    if "const" in schema and value != schema["const"]:
        errs.append(f"{path}: must be {schema['const']!r}, found {value!r}")
    if "enum" in schema and value not in schema["enum"]:
        errs.append(f"{path}: {value!r} is not one of {schema['enum']}")
    if isinstance(value, str):
        if "pattern" in schema and not re.search(schema["pattern"], value):
            errs.append(f"{path}: {value!r} does not match {schema['pattern']!r}")
        if "minLength" in schema and len(value) < schema["minLength"]:
            errs.append(f"{path}: shorter than {schema['minLength']} character(s)")
        if "format" in schema:
            if schema["format"] != "date-time":
                errs.append(f"{path}: unsupported format {schema['format']!r}")
            elif not _date_time(value):
                errs.append(f"{path}: {value!r} is not an RFC 3339 date-time")
    if isinstance(value, dict):
        props = schema.get("properties", {})
        for k in schema.get("required", []):
            if k not in value:
                errs.append(f"{path}.{k}: required property is missing")
        for k, v in value.items():
            if k in props:
                errs += validate(v, props[k], f"{path}.{k}")
            elif schema.get("additionalProperties") is False:
                errs.append(f"{path}.{k}: property is not allowed")
            elif isinstance(schema.get("additionalProperties"), dict):
                errs += validate(v, schema["additionalProperties"], f"{path}.{k}")
    if isinstance(value, list) and "items" in schema:
        for i, v in enumerate(value):
            errs += validate(v, schema["items"], f"{path}[{i}]")
    return errs


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    d = Path(argv[0] if argv else "status")
    try:
        schema = json.loads((d / "status.schema.json").read_text(encoding="utf-8"))
        doc = json.loads((d / "status.json").read_text(encoding="utf-8"))
    except (OSError, ValueError) as e:
        print(f"ERROR: {e}", file=sys.stderr)
        return 2
    errs = validate(doc, schema)
    for e in errs:
        print(f"ERROR: status.json {e}")
    print("status check: " + ("FAIL" if errs else "ok"))
    return 1 if errs else 0


if __name__ == "__main__":
    sys.exit(main())
