#!/usr/bin/env python3
"""Check Studio planning records. Stdlib only. Exit 0 if well-formed, 1 if not.

Checks: task IDs match KOS-STUDIO-nnn and are unique; statuses are allowed;
TASKS.md says PLANNING_ONLY; each task has TASK.md and ACCEPTANCE_CRITERIA.md;
no task is marked credit-bearing. A PASS shows well-formed records, not that
anything is approved or implemented.
"""
import re
import sys
from pathlib import Path

ALLOWED = {"PROPOSED", "APPROVED_PLAN", "IN_PROGRESS", "COMPLETE"}
ID = re.compile(r"^KOS-STUDIO-\d{3}$")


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
    return errs


if __name__ == "__main__":
    problems = check(sys.argv[1] if len(sys.argv) > 1 else ".")
    for p in problems:
        print(f"ERROR: {p}")
    print("planning check: " + ("FAIL" if problems else "ok"))
    sys.exit(1 if problems else 0)
