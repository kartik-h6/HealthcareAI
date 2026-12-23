# ADR-0002 — Candidate ranking without a classifier

| | |
|---|---|
| **Status** | Accepted |
| **Date** | 2026-12-23 |
| **Decided by** | Kartik H — project author |
| **Supersedes** | v0's RandomForest symptom classifier |

## Context

v0 trained a RandomForest on 48,000 rows across 221 binary symptom columns and 100 labels,
then reported its accuracy on a held-out split. The data was produced by
`ml/dataset_generator.py`, which inflates a base file by randomly adding up to three valid
symptoms per patient at p=0.40 and removing one at p=0.05, at seed 42.

The held-out set came from the same generator. The accuracy therefore measured how well the
model recovered the generator's rules, not how well it recognised disease.

Two options were considered for v1.

## Decision

**v1 ranks candidate conditions by weighted symptom overlap. It trains no model.**

The score is the harmonic mean of two quantities:

- **condition coverage** — how much of the condition's symptom picture the input accounts for;
- **input coverage** — how much of the input this condition explains.

Both are shown to the user alongside the matched and unmatched symptoms.

## Why the harmonic mean and not a simple ratio

Scoring on condition coverage alone rewards a condition with one symptom, which matches
everything and explains nothing. Scoring on input coverage alone rewards an over-broad
condition. The harmonic mean punishes both.

This was not obvious in advance. The first implementation used condition coverage alone, and
a test caught it: a single-symptom condition scored 1.0 and outranked a condition that
matched every symptom given. The formula was corrected. The test was not.

## Rejected alternatives

**Retrain the classifier on the same data.** Rejected: it would reproduce v0's central
defect — a number that measures a generator — and add a dependency on a training pipeline
nobody can validate.

**Train on real clinical data.** Rejected for now, not in principle: it needs ethics
approval, a dataset, and a validation protocol. That is a research programme, not a phase of
this project. Worth revisiting if the department wants to take it on.

**An LLM ranking conditions.** Rejected: a generated ranking cannot carry a per-claim
citation, cannot be reproduced, and cannot be explained line by line to a clinician.

**Rules written by hand per condition.** Rejected: 25 conditions times their symptom sets is
hundreds of hand-maintained entries, and it would encode clinical judgement as code where no
citation can attach to it.

## Consequences

**What this costs.** The output is less impressive than a model with an accuracy figure. It
also cannot capture interactions between symptoms, which a tree model could in principle.

**What this buys.** Every result is explainable: which symptoms matched, which did not, and
what the two coverage numbers were. That is usable in a clinical conversation. It is also
fast — no training, no model artefact, no version skew between a model file and its encoder.

**What it commits us to.** The weights matter more than they would in a model, and the
imported weights are currently the frequency of each symptom within that condition in v0's
**generated** training set. They are scaffolding. Replacing them with weights from a real
symptom-prevalence table is a Phase 3 task, recorded in `docs/03-references.md`.
