from pathlib import Path

import pytest

from tsl.register import COLUMNS, RegisterError, load_and_validate, load_register, validate

REGISTER = Path(__file__).resolve().parent.parent / "data" / "continental_drift" / "evidence_events.csv"


def _row(**overrides):
    row = {c: "" for c in COLUMNS}
    row.update(
        event_id="T01", tier="core", date_start="1960",
        event_title="Test event", event_description="A neutral description.",
        phenomenon="test", verification_status="candidate_unverified",
    )
    row.update(overrides)
    return row


def test_shipped_register_is_valid():
    rows = load_and_validate(REGISTER)
    assert len(rows) >= 15


def test_shipped_register_is_uncoded():
    # The register ships blank; coders fill it. If this fails, someone coded
    # it in place instead of using a coder copy.
    _, rows = load_register(REGISTER)
    for row in rows:
        for field in ("direction", "severity", "novelty", "independence"):
            assert row[field] == ""


def test_rejects_outcome_laden_description():
    problems = validate(COLUMNS, [_row(event_description="A decisive observation.")])
    assert any("decisive" in p for p in problems)


def test_rejects_theory_named_column():
    header = COLUMNS + ["popper_score"]
    problems = validate(header, [_row()])
    assert any("popper_score" in p for p in problems)


def test_rejects_out_of_range_severity():
    row = _row(direction="ambiguous", severity="4", novelty="1", independence="1", coder_id="A")
    problems = validate(COLUMNS, [row])
    assert any("severity" in p for p in problems)


def test_rejects_partially_coded_row():
    problems = validate(COLUMNS, [_row(severity="2")])
    assert any("partially coded" in p for p in problems)


def test_accepts_fully_coded_row():
    row = _row(direction="supports_alternative", severity="2", novelty="1", independence="2", coder_id="A")
    assert validate(COLUMNS, [row]) == []


def test_rejects_duplicate_ids():
    problems = validate(COLUMNS, [_row(), _row()])
    assert any("duplicate" in p for p in problems)


def test_load_and_validate_raises_on_bad_file(tmp_path):
    bad = tmp_path / "bad.csv"
    bad.write_text(",".join(COLUMNS) + "\nT01,core,notayear,,t,d,p,candidate_unverified,,,,,,,,,,,\n")
    with pytest.raises(RegisterError):
        load_and_validate(bad)


def test_source_audit_matches_register():
    import csv
    audit = REGISTER.parent / "source_audit.csv"
    with open(audit, newline="", encoding="utf-8") as handle:
        audit_ids = [row["event_id"] for row in csv.DictReader(handle)]
    _, rows = load_register(REGISTER)
    assert audit_ids == [row["event_id"] for row in rows]
