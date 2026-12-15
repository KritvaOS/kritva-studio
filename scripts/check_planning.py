#!/usr/bin/env python3
"""Check Studio planning records. Stdlib only. Exit 0 if well-formed, 1 if not.

Checks: task IDs match KOS-STUDIO-nnn and are unique; statuses are allowed;
TASKS.md says PLANNING_ONLY; each task has TASK.md and ACCEPTANCE_CRITERIA.md;
no task is marked credit-bearing (no weight or credit column in the TASKS.md
table, no Weight:/Credit: field in TASKS.md or a TASK.md); the program pins
hold (status/status.schema.json matches status/status.schema.json.sha256,
status/status.json names full 40-character commit SHAs, and every task it
reports has a TASKS.md row whose COMPLETE state agrees with the report).
A PASS shows well-formed records, not that anything is approved or implemented.
"""
import hashlib
import json
import re
import sys
from pathlib import Path

ALLOWED = {"PROPOSED", "APPROVED_PLAN", "IN_PROGRESS", "COMPLETE"}
ID = re.compile(r"^KOS-STUDIO-\d{3}$")
SHA = re.compile(r"^[0-9a-f]{40}$")
CREDIT_COLUMN = re.compile(r"weight|credit|points?", re.IGNORECASE)
CREDIT_FIELD = re.compile(r"^\s*(?:\*\*)?(?:weight|credit|credit-bearing)(?:\*\*)?\s*:", re.IGNORECASE)


def check_credit(root, text):
    """No local record marks a task credit-bearing; credit exists only in kritva-program."""
    errs = []
    for line in text.splitlines():
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if line.startswith("|") and cells and cells[0] == "Task ID":
            for c in cells:
                if CREDIT_COLUMN.search(c):
                    errs.append(f"TASKS.md: column {c!r} marks tasks credit-bearing; credit lives in kritva-program")
    files = [root / "planning" / "TASKS.md"] + sorted((root / "planning" / "tasks").glob("KOS-*/TASK.md"))
    for f in files:
        for n, line in enumerate(f.read_text().splitlines(), 1):
            if CREDIT_FIELD.match(line):
                errs.append(f"{f.relative_to(root)}:{n}: a Weight/Credit field marks the task credit-bearing; credit lives in kritva-program")
    return errs


def check_pins(root, register):
    """The program pins: the status schema SHA-256 pin and the status report's commits and tasks."""
    errs = []
    status = root / "status"
    schema, pin, report = status / "status.schema.json", status / "status.schema.json.sha256", status / "status.json"
    for f in (schema, pin, report):
        if not f.is_file():
            errs.append(f"{f.relative_to(root)} is missing")
    if errs:
        return errs
    pinned = pin.read_text().split()[0] if pin.read_text().split() else ""
    actual = hashlib.sha256(schema.read_bytes()).hexdigest()
    if actual != pinned:
        errs.append(f"status/status.schema.json sha256 {actual} does not match its pin {pinned!r}")
    try:
        doc = json.loads(report.read_text())
    except ValueError as e:
        return errs + [f"status/status.json is not valid JSON: {e}"]
    if not isinstance(doc, dict):
        return errs + ["status/status.json must be a JSON object"]
    commit = (doc.get("source") or {}).get("commit") if isinstance(doc.get("source"), dict) else None
    if not isinstance(commit, str) or not SHA.match(commit):
        errs.append(f"status/status.json source.commit {commit!r} is not a full 40-character commit SHA")
    for t in doc.get("tasks") or []:
        tid = t.get("task_id") if isinstance(t, dict) else None
        if tid not in register:
            errs.append(f"status/status.json reports {tid!r}, which has no row in TASKS.md")
            continue
        for ev in t.get("evidence") or []:
            c = ev.get("commit") if isinstance(ev, dict) else None
            if c is not None and (not isinstance(c, str) or not SHA.match(c)):
                errs.append(f"{tid}: evidence commit {c!r} is not a full 40-character commit SHA")
        if (t.get("execution") == "COMPLETE") != (register[tid] == "COMPLETE"):
            errs.append(f"{tid}: status.json execution {t.get('execution')!r} disagrees with TASKS.md status {register[tid]!r}")
    return errs


def check(root):
    root = Path(root)
    errs = []
    tasks = root / "planning" / "TASKS.md"
    if not tasks.is_file():
        return ["planning/TASKS.md is missing"]
    text = tasks.read_text()
    if "PLANNING_ONLY" not in text:
        errs.append("TASKS.md must state the PLANNING_ONLY classification")
    seen = set()
    register = {}
    for line in text.splitlines():
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if not line.startswith("|") or len(cells) < 5 or not cells[0].startswith("KOS-"):
            continue
        tid, status = cells[0], cells[3]
        if not ID.match(tid):
            errs.append(f"{tid}: task ID must look like KOS-STUDIO-nnn")
        if tid in seen:
            errs.append(f"{tid}: duplicate task ID")
        seen.add(tid)
        register[tid] = status
        if status not in ALLOWED:
            errs.append(f"{tid}: status {status!r} is not one of {sorted(ALLOWED)}")
        for name in ("TASK.md", "ACCEPTANCE_CRITERIA.md"):
            if not (root / "planning" / "tasks" / tid / name).is_file():
                errs.append(f"{tid}: planning/tasks/{tid}/{name} is missing")
    if not seen:
        errs.append("no task rows found in TASKS.md")
    for d in (root / "planning" / "tasks").glob("KOS-*"):
        if d.name not in seen:
            errs.append(f"{d.name}: task folder has no row in TASKS.md")
    errs += check_credit(root, text)
    errs += check_pins(root, register)
    return errs


if __name__ == "__main__":
    problems = check(sys.argv[1] if len(sys.argv) > 1 else ".")
    for p in problems:
        print(f"ERROR: {p}")
    print("planning check: " + ("FAIL" if problems else "ok"))
    sys.exit(1 if problems else 0)
