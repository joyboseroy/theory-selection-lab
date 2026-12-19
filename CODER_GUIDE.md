# Guide for blind coders

Time needed: roughly one to two minutes per event once the paper is read, plus reading time. Most of the work is reading.

## What you receive

- The source papers (or links), `CODING_PROTOCOL.md`, `programme_definitions.yaml` and a blank copy of `evidence_events.csv`.

## What you must not look at

- `docs/MODEL_SPECS.md`, any model output, any OpenAlex trajectory, and the other coder's file.

## Steps for each event

1. Read the primary source. If you cannot find it, mark `verification_status` as `dropped` and say why in `coding_notes`.
2. Check the date and description. Correct them if wrong, and note the change in `coding_notes`.
3. Write down, for this event alone, what the incumbent claim is and what the alternative claim is (the incumbent is not always the fixist view: in Sykes 1967 it is the simple-offset account, which is a dispute inside the mobilist camp).
4. Fill `incumbent_claim`, `alternative_claim`, `direction`, `severity`, `novelty`, `independence`, `coding_confidence`.
5. Set `verification_status` to `verified` only after reading the source yourself.

## Questions to ask yourself

- Direction: given only the evidence in this event and what was knowable at its date, which claim does it bear on? Not what we learned later.
- You know how the episode ended. Try to code as a reader in the year of publication would have. Say in `coding_notes` when you are unsure whether hindsight is shaping your score.
- Severity 3 is strong discriminating evidence, not a verdict.

## When you finish

Save your file as `coder_A.csv` or `coder_B.csv` and send it back. Do not discuss scores with the other coder until both files are in.
