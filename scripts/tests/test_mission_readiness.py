from datetime import date
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import mission_readiness as readiness
from gen_vi_register import Action, Item


def test_open_checkpoints_and_first_verification_dates(monkeypatch, tmp_path):
    action = Action("DA-01", "Brief dated 2026-11-01, request by 2026-11-15 and reply by 2027-01-05",
                    "PI", "2027-01-05", "Reply on file", "—", "Open", 13)
    closed = Action("DA-02", "Accepted", "PI", "2026-11-30", "Review record", "—", "Closed", 14)
    verification = Item("VI-01", "design.md", 21, "Measure", "Within tolerance", "SYS-001", "EM",
                        owner="Test lead", sort_date=date(2026, 12, 10))
    monkeypatch.setattr(readiness, "build", lambda root: ([verification], [action, closed], [], []))

    entries = readiness.collect(tmp_path)

    assert [(entry.due, entry.ident, entry.kind) for entry in entries] == [
        (date(2026, 11, 15), "DA-01", "Action checkpoint"),
        (date(2026, 12, 10), "VI-01", "Verification"),
        (date(2027, 1, 5), "DA-01", "Action"),
    ]
    assert entries[1].owner == "Test lead (PI until named)"
    assert entries[1].source == "design.md:21"
