# ADR-0001 — Clinical scope and diagnostic boundary

| | |
|---|---|
| **Status** | Accepted |
| **Date** | 2026-12-23 |
| **Decided by** | Kartik H — project author |
| **Supersedes** | Nothing. Formalises the boundary already enforced in code |

## Context

v0 predicted a disease from a list of symptoms and presented the result with a confidence
score. Its accuracy was measured against a dataset produced by the same generator that
produced the training data, so the number described the generator, not medicine. The output
was a label with no instruction attached.

Two questions had to be answered before v1 could be built:

1. Is a symptom-to-disease prediction safe to present to a person?
2. If not, what is the narrowest useful output that a pharmacist is qualified to reason
   about?

## Decision

**v1 does not diagnose, classify or predict.** It returns a triage tier and a list of
candidate conditions explicitly framed as worth discussing with a clinician.

The system will:

- screen for red flags before anything else, and escalate when one fires;
- return a four-tier urgency result: emergency, urgent, routine, self-care with review;
- rank candidate conditions by symptom overlap, showing matched and unmatched symptoms;
- attach care-navigation content, each block carrying a citation;
- refuse, structurally, to produce a diagnosis, a dose, or advice for a special population.

The system will not:

- diagnose, or produce wording that reads as a diagnosis;
- give any dose, strength, frequency or duration of any medicine;
- produce output for under-18s, pregnancy, or known renal or hepatic impairment;
- accept free-text clinical input;
- interpret images or scans.

## How the boundary is enforced

Not by policy alone. `TriageResponse` has no field capable of holding a diagnosis, so no
handler can return one. A fired red flag returns before candidates are assembled. The content
gate rejects dose-like text. Each of these has a test.

## Consequences

**What this costs.** The product is less impressive on first contact than a predictor. It
cannot answer "what do I have", which is what a person typically asks. It will look like a
smaller thing than v0 claimed to be.

**What this buys.** The output is defensible. A triage tier is the narrowest useful answer,
and it is the one a pharmacist is trained to give. It also keeps the project outside
India's medical-device software classification, which it would not survive being inside:
there is no validation, no QMS and no clinical evidence behind it.

**What it forecloses.** Adding a diagnosis feature later is not a feature request; it is a
different product with a different regulatory position. It would require superseding this
ADR and, realistically, a clinical trial.
