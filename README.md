# theory-selection-lab

What happens if you take three famous accounts of how science changes its mind, write each one down as an explicit rule, and feed all three the same historical evidence? This repository is an attempt to find out, using one episode: the slow shift from continental drift, through sea-floor spreading, to plate tectonics.

The question I am asking is a narrow one. Which formal theory-selection rules best reproduce the temporal signatures of historical scientific change? I am not trying to settle who was right, Popper, Kuhn or Lakatos. I am trying to see what each rule, taken literally, would predict for this one case, and compare that with how the literature actually moved.

No language models are used anywhere in the first version.

## How this started

It began with a virtual issue of AI Magazine dedicated to Daniel Kahneman, on human and machine intelligence. I read it looking for a research direction and ended up spending a long time on a different question: which thinkers, in any field, had theories concrete enough to be turned into running models, where the models had not already been built to death.

The list got long. I looked at the psychologists first (Skinner, Pavlov, R. D. Laing, and then the social psychologists), because their experiments are well documented and in principle repeatable. I looked at Schmidhuber's papers and the work of his students, hoping for gaps. I looked at sociology and Marxist economics, at legal theories, at Turing's work before the universal machine, at Kautilya's mandala theory of states, and at Ostrom's work on governing common resources. Some of these produced ideas I still like. Most were dropped for one of three reasons: the area was already crowded (anything that amounts to a society of LLM agents), the theory was too loose to formalise without inventing most of it, or the project would have taken years.

Two things pushed me towards the history of science. First, a project about how theories get chosen has a built-in test: history already happened, so there is a record to compare against. Second, I kept finding that the models of scientists as agents mostly skip the part that interests me, which is that the same pile of evidence can be read by three different rules and give three different stories.

I picked continental drift for practical reasons. It is the standard example in the philosophy of science. It has a long, well-documented incumbent period, a decade of fast change in the 1960s, and a literature that is mostly in English and mostly in journals that OpenAlex indexes. The evidence arrives as discrete, datable papers: a rock magnetism result here, a map of the sea floor there. That makes it possible to build a register of events rather than argue in generalities.

## The idea

Three rules, one body of evidence.

1. **Falsification (Popper).** A theory is rejected when a serious, independent result contradicts it and a rival with more testable content is available. In my version, rescuing a theory with an auxiliary assumption earns no credit. That last part is my reading of Popper's rule against ad hoc rescue, and other readings are possible.
2. **Crisis (Kuhn).** The incumbent absorbs anomalies without any change in confidence until they pile up past a threshold. Only then does the field become open to an alternative, and when it moves, it moves in a jump.
3. **Research programmes (Lakatos).** Programmes are scored on whether they predict new facts or only patch old failures. A programme is abandoned when a rival has been progressive and it has been degenerating for long enough, so change is gradual and the two coexist.

Each rule reads the same list of events. The rules are different only in what they do with the list.

```
published papers
      |
      v
evidence register (coded blind by two people, then frozen)
      |
      +--------------+--------------+
      |              |              |
 falsification     crisis       research programme
      |              |              |
      +--------------+--------------+
                     |
             simulated trajectories
                     |
     compared with OpenAlex discourse (main)
                  and citations (secondary)
```

The most important design decision is that the register has no theory-specific scores. A coder records what a paper reported, which claim it bears on, how serious it was, how new, and how independent of earlier evidence. Nobody records "this was a Popperian falsifier". If the register carried those labels, the models would be marked with the answer before they started. The OpenAlex data are never allowed to change the register, and the rules are written down and frozen before any simulated trajectory is compared with the real one.

## What I am hoping to learn

Whether the three formalisations can be told apart on this episode at all is a real possibility to check. If small changes in coding flip which rule fits best, then the honest result is that this episode cannot discriminate between them, and the paper should say so. If one rule does reproduce features such as a long plateau followed by a sharp drop in fixist vocabulary, that tells me something about which parts of each philosophy survive being made precise.

It could be useful to historians and philosophers of science as an open, inspectable register with its coding rules, which case studies of this kind rarely publish. It could be useful to people building agent-based models of science as a set of observed trajectories to test against. And it is a worked example of a pre-registered comparison in a field where most arguments are made after the data are known.

## Related work

Computational and agent-based models of scientific change already exist, for example Weisberg and Muldoon's epistemic landscapes and Thagard's computational work on conceptual revolutions. The history of this episode is documented by Oreskes, Frankel, Menard and others. What I have not found yet is a model that combines a frozen, event-level evidence register with explicit rival update rules and independent discourse and citation data. I say "have not found yet" because I have not completed a systematic search, and it is possible I have missed something. That search is on the to-do list below.

## Where things stand

Early. No scientific results have been generated yet. The repository holds the research design, candidate historical events, source notes, validation code and a draft model specification. The only thing run so far is the software tests, plus one coverage check of OpenAlex (how many works exist per year). I have not looked at any phrase or citation trajectories, and I will not before the register, rules and predictions are frozen.

- The research question and the episode are fixed.
- The register has 35 candidate events, 23 core and 12 optional. All are marked unverified and none is coded.
- I have read about twenty of the source papers and written neutral notes on them in `data/continental_drift/source_checks.md`. Several are still missing; `reading_list.md` has the full list.
- Most of the incumbent-side events (the objections and failed tests, as opposed to the successes of the new idea) are candidates only. Simpson 1943, du Toit 1944, Longwell 1944 and Jeffreys 1929 have been read. At least five confirmed events are needed before freezing.
- The model rules exist as a draft in `docs/MODEL_SPECS.md`. Every parameter is a choice of mine, run over a fixed grid, and the spec says so. It needs review, and an independent implementation, before it is frozen.
- `data/continental_drift/source_audit.csv` records, for each candidate event, whether the source has been found, the date checked, and a keep, merge or drop decision.

Each freeze (register, rules, predictions) will be tagged here and also deposited on Zenodo or OSF, so the date of each freeze is recorded by someone other than me. Corrections after a freeze get a new version (for example `register-v1.1`) with a written reason, never a silent edit.

Steps still to do, in order: finish reading and verifying the sources, find a second coder, code and adjudicate, freeze the register (tag `register-v1`), review and freeze the rules (`models-v1`), fill the predictions table (`predictions-v1`), and only then run the OpenAlex comparison and the sensitivity analysis. A systematic related-work search should happen before any claim of novelty.

## Limits

The register's dates and descriptions started from my memory and are marked `candidate_unverified` until a coder has read the paper. I treat them as leads.

OpenAlex coverage is thin before 1960. Only about half the works from 1960 to 1975 carry reference lists. Discourse, meaning how often phrases such as "continental drift" or "sea-floor spreading" appear, is therefore the primary observable, and citations are secondary.

Everyone who codes the evidence knows how the story ended, which is a standing risk of hindsight bias. The protocol asks coders to read as a reader in the publication year would have, and the sensitivity analysis varies the codes to see how much the result depends on them.

A single episode makes this a comparative case study. It cannot support a general claim about the philosophies of science, and the three rules here are my formalisations, one reasonable reading of each.

## Taking part

A second, independent coder is needed. Coders work from the papers and the protocol only, and do not see the model code or the OpenAlex results. See `CONTRIBUTING.md` and `CODER_GUIDE.md`. Help finding missing papers, or checking that the source notes describe the papers fairly, is also welcome.

## Layout

```
data/continental_drift/   register, coding protocol, programme vocabularies, source notes
docs/                     draft model specifications
tsl/                      register loader and validator
tests/                    tests
CONTRIBUTING.md           how to take part
CODER_GUIDE.md            guide for blind coders
```

To run the checks:

```
pip install -r requirements.txt
python -m pytest
```

The tests confirm that the register follows the protocol (no theory-named columns, no outcome wording, valid scales) and that it ships uncoded.

## Licence

MIT, see `LICENSE`. The historical descriptions in the register are paraphrases, not quotations from the cited works.
