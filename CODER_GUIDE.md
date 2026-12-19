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

## Borderline examples

These are invented. They are not rows in the register, and they carry no hint about how real rows should be coded. Their only purpose is to show the reasoning.

1. **A paper with a hedge.** A 1950s survey reports that rock magnetisation on two continents gives directions that disagree by about 30 degrees. The author lists three possible causes: movement of the continents, movement of the pole, and unstable magnetisation in the rocks. What does it bear on? It bears on a claim of fixed continents, and it does so only weakly, because two of the three causes leave the continents where they are. Direction: `contradicts_incumbent`. Severity: 1. Confidence: medium. Note in `coding_notes` that the author did not prefer drift.
2. **An argument with no new data.** A review restates earlier results and concludes that a mechanism is implausible. Novelty 0, independence 0. Direction depends on what the review is aimed at. Severity is rarely above 1, because nothing new has been shown.
3. **A paper that supports both sides.** A bathymetric survey finds a ridge that fits a spreading ocean floor but is also compatible with a sunken land bridge. Use `supports_both` and say what would separate the two. Do not choose the later accepted reading.
4. **A critic who concedes a point.** An author defends the alternative but admits that one of their own earlier arguments fails. That is two things in one paper. If the register row names the claim that was conceded, code that claim. If it names the defended claim, code that one. Check `incumbent_claim` and `alternative_claim` first, and note the other half in `coding_notes`.
5. **A measurement with a large error.** A repeated survey reports a shift of a few metres a year, and the author gives an error larger than the shift. Direction `ambiguous`, severity 0 or 1, and say that the error is the reason.
6. **A test of one camp against another within the same side.** Two mobilist accounts disagree about whether motion is by a transform offset or by a simple offset. The incumbent in that row is the simple-offset account. Do not code it against the fixist view.

When in doubt between two severity values, take the lower and put the reason in `coding_notes`. Coders are not asked to be generous to either side.
