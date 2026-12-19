# Model specifications (DRAFT v0, not frozen)

Status: draft for review. Nothing here has been implemented, and nothing here was chosen after looking at OpenAlex data. The freeze point is the tag `models-v1`, which comes after `register-v1`.

## Honest scope

These are simplified formalisations of three philosophies of science. They are one reasonable reading of each, not the only one, and the result of the study is about these formalisations, not about Popper, Kuhn or Lakatos themselves. Each rule below should be reviewed by someone who knows the philosophy before the freeze.

## Common setting

- Input: the frozen register, in date order, grouped by year. Fields used: `direction`, `severity` (0 to 3), `novelty` (0 to 2), `independence` (0 to 2), date.
- Programmes: one incumbent I and, over time, alternatives A (mobilist, spreading, plate). Each event names the claim pair it bears on.
- Output per rule: a yearly series `conf(P, t)` in [0, 1] for each programme, and a yearly flag `adopted(P, t)`.
- Event weight, used by all three rules: `w = severity * (1 + independence) * (1 + novelty)`. Defined once so that no rule gets a private weighting.
- Parameters are set from the structural definition of each rule, then run over a pre-specified grid. All grid results are reported. No parameter is fitted to the observed discourse, and the grid is fixed in this file before any trajectory is compared.

## Rule 1: falsification (Popper)

State: `falsified(I)`, `content(A)`.

- An event is a falsifier of I if its direction is `contradicts_incumbent`, severity is at least `s_min`, and independence is at least 1.
- `content(A)` is the cumulative weight of events with direction `supports_alternative` and novelty at least 1 (corroborated novel predictions).
- Decision: I is rejected in the first year in which a falsifier exists and `content(A) >= c_min`. Before that, confidence in I stays flat. Rescue by auxiliary change is not credited: an event coded `supports_incumbent` with novelty 0 adds nothing.
- Grid: `s_min` in {2, 3}, `c_min` in {1, 3, 6}.

## Rule 2: crisis (Kuhn)

State: `anomaly(t)`, `solved(I, t)`, `solved(A, t)`.

- `anomaly(t)` is the cumulative weight of events contradicting I, discounted by `decay` per year.
- `solved(P, t)` is the cumulative weight of events supporting P.
- Normal science: while `anomaly(t) < theta * solved(I, t)`, confidence in I does not change, however many anomalies arrive.
- Crisis: when `anomaly(t) >= theta * solved(I, t)`, the rule opens a window in which A can be adopted once `solved(A, t) >= solved(I, t)`. Adoption is a jump.
- Grid: `theta` in {0.25, 0.5, 1.0}, `decay` in {0.0, 0.05, 0.1}.

## Rule 3: research programmes (Lakatos)

State: `progress(P, t)`.

- Progressive step for P: an event with direction `supports_P` and novelty at least 1, weight `w`.
- Degenerating step for P: an event coded `supports_incumbent` with novelty 0 that follows, within `window` years, an event contradicting P (an accommodation of a known anomaly), weight `w`.
- `progress(P, t)` is the cumulative progressive weight minus the cumulative degenerating weight.
- Decision: the programme with the higher `progress` is favoured. A switch happens only if a rival has had higher `progress` for `k` consecutive years. Programmes can coexist while neither condition holds, so change is gradual.
- Grid: `window` in {3, 5, 8}, `k` in {2, 4, 6}.

## Observables the rules differ on

These must match the table in `CODING_PROTOCOL.md` section 8. The expected differences below are hypotheses about the rules, to be tested by the unit tests on synthetic sequences, not assumed:

- Persistence after a first severity 2 or 3 contradiction: shortest under Rule 1, longest under Rule 2.
- Abruptness: highest under Rules 1 and 2, lowest under Rule 3.
- Anomaly tolerance: near zero under Rule 1, large under Rule 2, intermediate under Rule 3.
- Coexistence: longest under Rule 3.

If a synthetic test shows two rules cannot differ on an observable, that observable is removed from the predictions table.

## Tests required before models-v1

1. A synthetic sequence of ten high-severity contradictions followed by one strong supporting event for A: Rules 1 and 2 must give different persistence.
2. A sequence of slowly alternating events: Rule 3 must give a coexistence period, Rule 1 must not.
3. Reordering events within a year must not change any output.
4. Multiplying every event weight by a constant must leave Rule 2 adoption years unchanged, because `theta` is a ratio. The test also documents that Rules 1 and 3 are not scale-free.

## Open questions for review

- Whether `w` should include novelty for Rule 2. A Kuhnian reading may not want it.
- Whether alternatives should be tracked as a chain (drift, spreading, plate) or as a single rival.
- Whether the incumbent should be redefined at transition points (for example the mobilist view becoming the incumbent when plate tectonics is the new alternative).
