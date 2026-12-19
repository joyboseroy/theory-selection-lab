# Coding protocol: continental drift evidence register

This file governs how `evidence_events.csv` is filled. The CSV is a data collection instrument. It contains no scores until coders fill it, and it contains no theory-specific columns.

## 1. What counts as an event

A published observation, measurement, hypothesis, quantitative test, or documented scientific objection that changes the evidential situation. Not events: "scientists became convinced", "the theory was accepted", "X was vindicated". Those are outcomes and must never enter the register.

Descriptions must be neutral, one to three sentences. Do not use: vindicated, revolutionary, decisive, accepted, failed, paradigm shift, breakthrough, confirmed (as an outcome).

## 2. Required sources

Each event needs one primary source (the paper or book itself, read by the coder) and one secondary historical account. Facts, dates and descriptions in the starting CSV are candidates from memory, with `verification_status = candidate_unverified`. A coder changes this to `verified` only after reading the primary source, or deletes the event if it cannot be found. Optional-tier events can be dropped.

## 3. Fields coders fill

| Field | Values |
|---|---|
| incumbent_claim | programme id of the incumbent the event bears on (normally `P_fixist`) |
| alternative_claim | programme id of the alternative it bears on (`P_mobilist`, `P_spreading` or `P_plate`) |
| direction | supports_incumbent, supports_alternative, supports_both, contradicts_incumbent, contradicts_alternative, ambiguous, not_applicable |
| severity | 0 to 3 (below) |
| novelty | 0 to 2 (below) |
| independence | 0 to 2 (below) |
| coding_confidence | high, medium, low |
| coding_notes | factual notes and uncertainty only |

Direction question: "Given only the evidence described in this event and what was knowable at its date, which claim does it bear on?" Not: "what did we later learn it meant?"

Severity (0 to 3), relative to the claim named in the row:
- 0: no meaningful evidential impact
- 1: weak anomaly or modest support
- 2: substantial challenge or support that requires explanation
- 3: strong discriminating evidence that materially changes the relative plausibility of the competing claims

Do not use the word decisive for 3.

Novelty: 0 largely replication; 1 substantially new evidence or extension; 2 qualitatively new observation or test.

Independence: 0 depends on essentially the same data as an earlier event; 1 partially independent; 2 substantially independent.

## 4. Two incumbent-side events are not enough

The register must contain objections, failed tests and incumbent-side observations, not only successes of the alternative. The starting file has only E03a to E03c and E04 on that side. Before freezing, the coders must search the two secondary accounts for further incumbent-side events (target: at least five) and add them. If fewer can be documented, say so in the paper; the Popper test is weaker without them.

## 5. Blind coding and adjudication

- Two coders (A and B) work independently from the source PDFs, this protocol and the CSV.
- Coders do not see model code, OpenAlex trajectories, or any model prediction.
- Each coder saves their own copy: `coder_A.csv`, `coder_B.csv`.
- Do not average. Disagreements are recorded and adjudicated in `adjudication_log.csv` with columns: `event_id, field, coder_A, coder_B, adjudicated, rationale`.
- Report agreement: weighted Cohen's kappa for severity, Cohen's kappa for direction, novelty and independence.
- If only one coder is available, say so explicitly in the paper and rely more heavily on the sensitivity analysis.

## 6. Freeze procedure

Order of operations, with a git commit and tag at each freeze:
1. Register filled, adjudicated, committed, tagged `register-v1`.
2. Model update rules and parameters written down (from the philosophy-of-science literature, not tuned), committed, tagged `models-v1`.
3. Predictions table (section 8) filled in and committed, tagged `predictions-v1`.
4. Only then run OpenAlex trajectories and compare.

The OpenAlex layer never feeds back into the register. There are no per-theory score columns anywhere; the three models differ only in their update rules applied to the same register.

## 7. Sensitivity analysis (run after step 4)

- Baseline: adjudicated scores.
- Severity perturbed by plus or minus 1, clipped to 0 to 3, many random draws.
- Direction: for events coded ambiguous, random flips between plausible directions.
- Event deletion: remove 10 to 20 percent of events at random, many draws.
- Report whether the qualitative ordering of the three models and their trajectory shapes is stable. If small coding changes reverse the result, report that: it means the three formalisations are not identifiable from this episode.

## 8. Predictions table (fill before running anything)

| Observable | Popper rule | Kuhn rule | Lakatos rule | Observed |
|---|---|---|---|---|
| Persistence after first severity>=2 event against incumbent | | | | |
| Abruptness of incumbent decline | | | | |
| Anomaly tolerance (number of severity>=2 events absorbed before decline) | | | | |
| Evidence-to-discourse lag | | | | |
| Coexistence period of incumbent and alternative | | | | |
| Cross-citation before transition | | | | |

Leave "Observed" empty until step 4. A prediction that cannot differ between the three rules should be removed, since it cannot discriminate.

## 9. Model interface (for later)

Each model takes the frozen register in date order and returns a time series of its confidence in each programme. Parameters come from the written rule (for example an anomaly threshold for the Kuhn rule), are set before looking at OpenAlex, and are not fitted to this episode. With one quantitative episode, results are a comparative case study, not a general test of the philosophies.

## 10. Source audit before coding

Before anyone codes, every candidate event goes through the audit recorded in `source_audit.csv`: primary source located, date verified, what happened (in your own words), whether it qualifies as an evidence event, whether it is atomic, and a decision (keep, merge, drop). An event is atomic if it reports one finding or one objection. An event that bundles several (for example a symposium) should be split or reduced to the one finding the register needs. Two events that report the same finding should be merged.

## 11. Corrections after a freeze

After `register-v1`, historical data are not changed because a model gave an inconvenient result. A correction creates a new version (`register-v1.1` for a fix, `register-v2` for a restructure), with the reason, the rows changed and the date written in `CHANGELOG.md`. Results are reported against the version they used.

## 12. External record of each freeze

Each tag (`register-v1`, `models-v1`, `predictions-v1`) is also deposited as a dated snapshot on Zenodo or OSF, so the order of the freezes can be checked independently of the repository.
