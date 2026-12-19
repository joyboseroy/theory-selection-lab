# Contributing

The most useful contribution is independent coding of the evidence register. The design depends on two coders who have not seen the models or the OpenAlex data.

## Ways to help

1. **Blind coder.** Read `CODER_GUIDE.md`, then code a copy of `data/continental_drift/evidence_events.csv` from the source papers. Do not open `docs/MODEL_SPECS.md` or any trajectory output before you finish.
2. **Source finder.** Several papers in `data/continental_drift/reading_list.md` are marked as not in hand. A scan or a library copy, with page numbers, is a real help. Please do not send material you are not allowed to share.
3. **Historian of science or geologist.** Check that the neutral notes in `source_checks.md` describe the papers fairly, and suggest incumbent-side events that are missing.
4. **Code review.** The loader and validator are in `tsl/register.py`.

## Ground rules

- Do not add outcome wording to the register (vindicated, decisive, accepted, and so on). The tests reject it.
- Do not add per-theory columns. The tests reject those too.
- Quotations from papers stay short. Paraphrase otherwise.
- Disagreements between coders are logged, never averaged.

## Before you open a pull request

```
pip install -r requirements.txt
python -m pytest
```
