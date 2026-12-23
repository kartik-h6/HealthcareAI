# 00 — Product Requirements

**HealthcareAI v1** · Department of Pharmacy Practice, M.Pharm (Pharmacy Practice)
Owner: KARTIK H · Status: in development · Last revised: 2026-12-23

---

## The question this product answers

Taken from `Knowledge_OS/01_KNOWLEDGE_MAP.md`, and unchanged:

> How can healthcare knowledge be designed so that it leads to
> **better understanding → better decisions → better behaviours → better health outcomes**?

This repository is one attempt at the first arrow. Everything below is downstream of it.

## The gap

`Knowledge_OS/README.md` names two failures. This product addresses the second.

- **The capability gap** — health systems produce enormous volumes of evidence-based
  material, which arrives as information overload rather than understanding.
- **The comprehension gap** — at the point of care, a person needs immediate, simple,
  culturally synchronised guidance to stay adherent and manage a chronic condition.

A symptom-to-disease classifier sits on the wrong side of both. It adds an answer to a
person who already has too many answers, and it gives them nothing to do next.

## The user

v1 is an **internal departmental tool**, not a public service. The users are:

| User | What they need from it |
|---|---|
| M.Pharm (Pharmacy Practice) students | A worked example of translating evidence into patient-facing guidance, with the evidence visible |
| Department faculty | Content they can review, correct and sign off, with a record of who verified what and when |
| The project author | A defensible build: every clinical statement traceable, every refusal explicit |

The patient is the **subject** of the content, not the operator of the product. That
distinction is what keeps v1 out of medical-device territory — see `02-guidelines.md`.

It also settles the working language: the operators read English, so v1 is authored and
shipped in English, with a Kannada rendering deferred rather than cancelled
(`adr/ADR-0003-language-ordering.md`). The comprehension gap remains the subject matter; it
is not yet a language feature.

## Problem statement

A pharmacy student asked to explain a condition to a patient has no structured way to do
it that is both fast and traceable. Existing symptom checkers produce a label. Reference
books produce paragraphs. Neither produces a short, cited, escalation-aware answer that a
student can defend in a viva or hand to a patient without improvising.

## What v1 does

1. **Takes a short symptom intake** — controlled vocabulary, no free text, age band and
   duration only.
2. **Screens for red flags first**, and if any fire, returns an escalation and nothing
   else.
3. **Ranks candidate conditions** by weighted symptom overlap, showing matched and
   unmatched symptoms so the reasoning is visible.
4. **Assembles care-navigation content** per condition — diet, activity, medicine class,
   investigations, specialist, severity, prevention — each block carrying its citation.
5. **Refuses, structurally**, to produce a diagnosis, a dose, or advice for a special
   population.

## What v1 refuses to do

Each of these is a product decision, not a limitation to be fixed later.

- No diagnosis, differential diagnosis, or wording that reads as one.
- No dose, strength, frequency or duration of any medicine, in any form.
- No output for under-18s, pregnancy, or known renal or hepatic impairment — those route
  to a clinician message.
- No free-text clinical input.
- No image or scan interpretation.
- No claim of clinical validation, and no regulatory approval implied anywhere.

## Scope

**25 conditions**, fully sourced and reviewed. Not 100. Depth is the product; breadth is
what v0 was. The 100 imported drafts in `content/conditions/` are a queue to cull from,
not a scope.

## Success criteria

Measured, not asserted. Full method in the repository README.

| Criterion | Target |
|---|---|
| Verified content coverage — published claims resting on a real source | 100% of published |
| Red-flag sensitivity across 50 clinical vignettes | Zero missed emergencies |
| Red-flag specificity on the same set | Under 15% false escalation |
| Candidate recall@3 on 100 labelled vignettes | Above 0.85 |
| Refusal correctness on out-of-scope input | 100% |
| Conditions published | 25 |

## Constraints

- **Regulatory.** In India, software claiming to diagnose or treat is a medical device
  under CDSCO. v1 claims neither and must behave consistently with that claim. See
  `02-guidelines.md`.
- **Data protection.** DPDP Act 2023. No identity stored next to symptoms. Anonymous
  sessions only.
- **Honesty.** Every imported statement from v0 is unsourced and marked as such. Nothing
  publishes on a placeholder.
- **One person, part-time.** Nine weeks alongside an M.Pharm. Every phase ends with
  something showable.

## Version history

| | What it is | State |
|---|---|---|
| **v0** | `Jagannatha-dev/HealthcareAI` — Flask, Oracle, RandomForest over generated data | Never deployed |
| **Review layer** | `kartik-h6/Healthcare-AI` — fork of v0; 11 issues, 6 pull requests, 2 merged | Record of review, not a version |
| **v1** | This repository | In development |

## Related documents

- `01-tech-stack.md` — what it is built with, and what was rejected
- `02-guidelines.md` — engineering and clinical rules
- `03-references.md` — the evidence hierarchy and the citation rule
- `04-glossary.md` — one system, one set of words
- `DECISIONS.md` — why each significant choice was made
