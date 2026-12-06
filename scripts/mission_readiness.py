#!/usr/bin/env python3
"""List open mission actions and first verification events through a planning date."""

from __future__ import annotations

import argparse
import re
from dataclasses import dataclass
from datetime import date, timedelta
from pathlib import Path

from gen_vi_register import ISO, REPO, SCHEDULE, UNNAMED, build

CHECKPOINT = re.compile(r"\b(?:by|on)\s+" + ISO.pattern)


@dataclass(frozen=True)
class Entry:
    due: date
    ident: str
    kind: str
    owner: str
    task: str
    criterion: str
    source: str


def collect(root: Path) -> list[Entry]:
    items, actions, problems, _ = build(root)
    if problems:
        raise ValueError("\n".join(problems))

    entries = []
    for action in actions:
        if action.status != "Open":
            continue
        deadlines = sorted(date.fromisoformat(value) for value in set(ISO.findall(action.due)))
        final_due = deadlines[-1]
        checkpoints = {date.fromisoformat(value) for value in CHECKPOINT.findall(action.action)}
        checkpoints = {day for day in checkpoints if day < final_due}
        for due in sorted(set(deadlines) | checkpoints):
            kind = "Action" if due == final_due else "Action checkpoint"
            entries.append(Entry(due, action.ident, kind, action.owner, action.action,
                                 action.criterion, f"{SCHEDULE}:{action.line}"))

    for item in items:
        if item.status == "Open" and item.sort_date is not None:
            owner = item.owner if item.owner.startswith("PI") else item.owner + UNNAMED
            entries.append(Entry(item.sort_date, item.ident, "Verification", owner, item.test,
                                 item.criterion, f"{item.source}:{item.line}"))

    return sorted(entries, key=lambda entry: (entry.due, entry.ident))


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--as-of", type=date.fromisoformat, default=date.today())
    parser.add_argument("--through", type=date.fromisoformat, help="inclusive, defaults to 30 days after --as-of")
    args = parser.parse_args()
    through = args.through or args.as_of + timedelta(days=30)
    if through < args.as_of:
        parser.error("--through must be on or after --as-of")

    try:
        entries = [entry for entry in collect(REPO) if entry.due <= through]
    except ValueError as exc:
        parser.exit(1, f"Could not read the mission baseline:\n{exc}\n")

    past = sum(entry.due < args.as_of for entry in entries)
    print(f"Open in the repository as of {args.as_of}, through {through}")
    print(f"{past} entries past baseline date, {len(entries) - past} due in the window. "
          "An open action can contain checkpoints completed outside the repository.")
    for entry in entries:
        timing = "PAST BASELINE" if entry.due < args.as_of else "DUE"
        print(f"\n{entry.due}  {timing:13}  {entry.ident}  {entry.kind}  {entry.owner}")
        print(f"  {entry.task}")
        if entry.criterion != entry.task:
            print(f"  Evidence required: {entry.criterion}")
        print(f"  Source: {entry.source}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
