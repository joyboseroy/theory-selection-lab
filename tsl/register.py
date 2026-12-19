"""Load and validate the evidence register.

Nothing in this module knows about Popper, Kuhn or Lakatos. The register is a
factual instrument; the models read it, they never write to it.
"""
import csv
import re
from pathlib import Path

COLUMNS = [
    "event_id", "tier", "date_start", "date_end", "event_title",
    "event_description", "phenomenon", "verification_status",
    "incumbent_claim", "alternative_claim", "direction", "severity",
    "novelty", "independence", "source_primary", "source_secondary",
    "coder_id", "coding_confidence", "coding_notes",
]
TIERS = {"core", "optional"}
VERIFICATION = {"candidate_unverified", "verified", "dropped"}
DIRECTIONS = {
    "supports_incumbent", "supports_alternative", "supports_both",
    "contradicts_incumbent", "contradicts_alternative", "ambiguous",
    "not_applicable",
}
CONFIDENCE = {"high", "medium", "low"}
SCALES = {"severity": (0, 3), "novelty": (0, 2), "independence": (0, 2)}
CODED_FIELDS = ["direction", "severity", "novelty", "independence", "coder_id"]
FORBIDDEN_WORDS = (
    "vindicated", "revolutionary", "decisive", "accepted", "failed",
    "paradigm shift", "breakthrough",
)
MODEL_NAME_PATTERN = re.compile(r"popper|kuhn|lakatos", re.IGNORECASE)


class RegisterError(ValueError):
    """Raised when a register file does not meet the protocol."""


def load_register(path):
    with open(Path(path), newline="", encoding="utf-8") as handle:
        reader = csv.DictReader(handle)
        header = reader.fieldnames or []
        rows = list(reader)
    return header, rows


def _blank(value):
    return value is None or value.strip() == ""


def validate(header, rows):
    """Return a list of problems. An empty list means the register is valid."""
    problems = []

    if list(header) != COLUMNS:
        problems.append(f"columns differ from the protocol: {header}")
    for name in header:
        if MODEL_NAME_PATTERN.search(name):
            problems.append(f"column '{name}' names a theory; the register must be theory-neutral")

    seen = set()
    for row in rows:
        eid = row.get("event_id", "")
        where = f"{eid or '<no id>'}"
        if _blank(eid):
            problems.append("a row has no event_id")
        elif eid in seen:
            problems.append(f"{where}: duplicate event_id")
        seen.add(eid)

        if row.get("tier") not in TIERS:
            problems.append(f"{where}: tier must be one of {sorted(TIERS)}")
        if row.get("verification_status") not in VERIFICATION:
            problems.append(f"{where}: bad verification_status")

        start = row.get("date_start", "")
        end = row.get("date_end", "")
        if not start.isdigit():
            problems.append(f"{where}: date_start must be a year")
        elif not _blank(end):
            if not end.isdigit() or int(end) < int(start):
                problems.append(f"{where}: date_end must be a year not before date_start")

        text = f"{row.get('event_title', '')} {row.get('event_description', '')}".lower()
        for word in FORBIDDEN_WORDS:
            if word in text:
                problems.append(f"{where}: outcome-laden word '{word}' in title or description")

        direction = row.get("direction", "")
        if not _blank(direction) and direction not in DIRECTIONS:
            problems.append(f"{where}: direction '{direction}' not allowed")
        for field, (low, high) in SCALES.items():
            value = row.get(field, "")
            if _blank(value):
                continue
            if not re.fullmatch(r"-?\d+", value.strip()) or not (low <= int(value) <= high):
                problems.append(f"{where}: {field} must be an integer from {low} to {high}")
        conf = row.get("coding_confidence", "")
        if not _blank(conf) and conf not in CONFIDENCE:
            problems.append(f"{where}: coding_confidence must be high, medium or low")

        filled = [f for f in CODED_FIELDS if not _blank(row.get(f, ""))]
        if filled and len(filled) != len(CODED_FIELDS):
            missing = [f for f in CODED_FIELDS if f not in filled]
            problems.append(f"{where}: partially coded, missing {missing}")

    return problems


def load_and_validate(path):
    header, rows = load_register(path)
    problems = validate(header, rows)
    if problems:
        raise RegisterError("\n".join(problems))
    return rows
