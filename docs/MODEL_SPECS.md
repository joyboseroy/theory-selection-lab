# Model specifications (DRAFT v0.2, not frozen)

Status: draft for review. Nothing here is implemented, and nothing here was chosen after looking at OpenAlex trajectories. The freeze point is the tag `models-v1`, which comes after `register-v1`.

The test for this file: could a person who has not read any philosophy of science implement all three rules from this text alone, without making a single substantive choice? Where the answer is no, the file is unfinished. Before `models-v1`, a second person should implement it independently, and any place where the two implementations differ is a gap in this file to be closed in writing.

## Scope and honesty

These are simplified formalisations of three philosophies. They are one reasonable reading of each. Some choices are contested. In particular, Rule 1 gives no credit to rescue by auxiliary assumption, which is a methodological choice about how to read Popper, and Rule 3's definition of a degenerating step is mine. The study is about these formalisations, not about Popper, Kuhn or Lakatos. Someone who knows the philosophy should review each rule before the freeze.

The philosophy gives structure, not numbers. Every parameter value below is my choice, set before looking at any trajectory. None is derived from the literature and none is fitted. That is why each parameter is run over a fixed grid and every grid result is reported.

## 1. Inputs and bookkeeping

1. The input is the frozen register. Events with `verification_status = dropped` are removed. Events not marked `verified` stay in only if the adjudicated register says so.
2. Time is in whole years. An event's year is the year in `date_start`. `date_end` is ignored.
3. Events in the same year are processed together, as sums, so their order never matters.
4. An event names an incumbent claim I (`incumbent_claim`) and an alternative claim A (`alternative_claim`). A pair (I, A) is a contest. Each rule is run separately on every contest that appears in the register. Events update only the contest they name.
5. Event weight, used by all three rules: `w = severity * (1 + independence) * (1 + novelty)`. A severity of 0 gives w = 0. No rule has a private weighting.

## 2. How each direction is counted (all rules)

| direction | effect |
|---|---|
| supports_incumbent | adds w to the support of I |
| supports_alternative | adds w to the support of A |
| supports_both | adds w to the support of I and of A |
| contradicts_incumbent | adds w to the contradiction of I |
| contradicts_alternative | adds w to the contradiction of A |
| ambiguous | no effect, and the event is listed in the output |
| not_applicable | no effect |

`S(P, t)` is the cumulative support of programme P up to year t, and `C(P, t)` the cumulative contradiction. The share of events coded ambiguous is reported with every result. The sensitivity analysis flips ambiguous events between plausible directions.

## 3. When a rival is available (all rules)

A is available in a contest from the first year in which the register holds an event with direction `supports_alternative` for A, with novelty at least 1 and severity at least 1. Before that year, no rule may adopt A. This single definition is shared so that rivals do not enter differently under different rules.

## 4. Output of every rule

For each contest: the adoption year of A over I (or none), and a yearly series `conf(P, t)` in [0, 1] for P in {I, A}, with `conf(I, t) + conf(A, t) = 1`.

## 5. Rule 1: falsification (Popper)

State: `falsified(I, t)` and `content(A, t)`.

- A falsifier of I is an event with direction `contradicts_incumbent`, severity at least `s_min` and independence at least 1.
- `falsified(I, t)` is true from the year of the first falsifier.
- `content(A, t)` is the sum of w over events with direction `supports_alternative` and novelty at least 1 (corroborated novel predictions).
- A is adopted in the first year t in which A is available, `falsified(I, t)` is true, and `content(A, t) >= c_min`.
- Events coded `supports_incumbent` have no effect. Rescue earns no credit.
- Confidence is a step: `conf(I, t) = 1` before the adoption year and 0 from it onwards.
- Grid: `s_min` in {2, 3}, `c_min` in {2, 6, 12}.

## 6. Rule 2: crisis (Kuhn)

State: `anomaly(I, t)`, `crisis(I, t)`, `net(A, t)`.

- `anomaly(I, t) = sum over contradicting events e of w_e * (1 - decay)^(t - year_e)`. Contradictions of I only, earlier than or equal to t.
- A crisis opens in the first year in which `anomaly(I, t) >= Theta`. It then stays open. Before that year, confidence in I does not change, however many anomalies arrive.
- `net(A, t) = S(A, t) - C(A, t)`. A is viable when `net(A, t) >= m_min`.
- A is adopted in the first year in which a crisis is open, A is available and A is viable.
- Confidence is a step, as in Rule 1.
- Grid: `Theta` in {6, 12, 24}, `decay` in {0, 0.05, 0.1}, `m_min` in {3, 6}.

## 7. Rule 3: research programmes (Lakatos)

State: `progress(P, t)` for P in {I, A}.

- A progressive step for P is an event that supports P (direction `supports_incumbent` when P is I, `supports_alternative` when P is A) with novelty at least 1, and it has weight w.
- A degenerating step for P is an event with direction `supports_incumbent` (for P = I) or `supports_alternative` (for P = A), with novelty 0, such that the register holds an event contradicting P, with the same `phenomenon` value, in the `window` years up to and including the year of the step. This is an accommodation of a known anomaly. It has weight w.
- `progress(P, t)` is the cumulative progressive weight minus the cumulative degenerating weight, up to year t.
- Confidence: `conf(P, t) = max(0, progress(P, t)) / (max(0, progress(I, t)) + max(0, progress(A, t)))`, and 0.5 each when both are 0. Change is therefore gradual, and the two programmes coexist while both have positive progress.
- A is adopted in the first year in which A is available and `progress(A, t) > progress(I, t)` has held for `k` consecutive years.
- Grid: `window` in {3, 5, 8}, `k` in {2, 4, 6}.

Known weakness, kept visible: the register may hold few incumbent-side events with novelty at least 1, so `progress(I, t)` may stay near 0 and Rule 3 will adopt A about `k` years after A becomes available. How reliable that is depends on the incumbent-side coverage, which is why at least five confirmed incumbent-side events are required before the freeze.

## 8. What counts as the comparison

The comparison metric is fixed in `predictions-v1`, before any trajectory is compared. Candidates, all computed from the model output and the discourse series by the same code: adoption year of A over I against the year in which A's share of the phrase counts crosses 0.5; the length of the period in which both shares lie between 0.2 and 0.8; and the maximum one-year change in share. Observables that two rules cannot differ on are removed from the predictions table.

## 9. Hypotheses about how the rules differ

These are hypotheses to be checked by the synthetic tests, not assumed:

- Persistence after a first severity 2 or 3 contradiction: shortest under Rule 1, longest under Rule 2.
- Abruptness: highest under Rules 1 and 2, lowest under Rule 3.
- Anomaly tolerance: near zero under Rule 1, large under Rule 2, intermediate under Rule 3.
- Coexistence: longest under Rule 3.

## 10. Tests required before models-v1

1. Ten high-severity contradictions of I, then one strong supporting event for A: Rules 1 and 2 must give different persistence.
2. A slowly alternating sequence: Rule 3 must give a coexistence period and Rule 1 must not.
3. Reordering events within a year must change no output.
4. Multiplying every event weight by a constant must leave Rule 1 and Rule 3 adoption years unchanged. It changes Rule 2 results only through `Theta` and `m_min`, and the test records how.
5. An event coded `ambiguous` must change no state variable.
6. A contest with no available rival must never produce an adoption.
7. Two independent implementations, written from this file by different people, must agree on every test sequence.

## Open questions for review

- Whether `w` should include novelty for Rule 2. A Kuhnian reading may not want it.
- Whether a programme adopted as the new incumbent should have its earlier contradictions carried over or reset.
- Whether severity 1 events should count as falsifiers anywhere.
