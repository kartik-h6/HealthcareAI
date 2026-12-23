# 04 — Glossary

> One system, one set of words. Borrowed from `Knowledge_OS/GLOSSARY.md`, same principle.

## Versions

- **v0** — `Jagannatha-dev/HealthcareAI`. The original skeleton: Flask, Oracle, a
  RandomForest over generated data. Never deployed.
- **Review layer** — `kartik-h6/Healthcare-AI`, my fork of v0. Eleven issues, six pull
  requests, two merged. A record of review, not a product version.
- **v1** — this repository. Built from scratch.

## Content

- **Condition** — one of the 25 in scope. A `content/conditions/*.yml` file.
- **Content block** — one unit of patient-facing text attached to a condition: diet,
  activity, medicine, tests, specialist, prevention, severity, appointment prep, or when to
  seek care.
- **Claim** — a single statement inside a content block. The unit that must carry a source.
- **Source** — a row in `content/sources.yml`. A named, dated, published reference.
- **Placeholder source** — `src-v0-unsourced`. Marks a claim whose source is missing. Cannot
  back a published claim.
- **Verified coverage** — the share of content blocks resting on a non-placeholder source.
  The only coverage number that counts.
- **Evidence shelf** — the set of sources gathered before a claim is allowed to publish.
- **Draft / in review / published** — the three states a condition file moves through.

## Safety

- **Triage tier** — the output of the system: emergency, urgent, routine, or self-care with
  review. Not a diagnosis.
- **Red flag** — a rule that escalates immediately and suppresses everything else.
- **Protocol reference** — the published protocol a red-flag rule derives from. Required on
  every rule; no rule exists without one.
- **Refusal** — a deliberate, structural non-answer: no dose, no special-population output,
  no free-text clinical input, no diagnosis.
- **Candidate** — a condition worth discussing with a clinician. Never a prediction.

## Method

- **Weighted overlap** — the ranking score: the harmonic mean of condition coverage and
  input coverage. Transparent by design; a classifier is not.
- **Vignette** — a hand-written clinical scenario used to test red-flag sensitivity and
  candidate recall. Fifty for triage, one hundred for retrieval.
- **The gate** — `scripts/validate_content.py`. Fails the build on an unsourced published
  claim, a placeholder behind a published claim, a red flag without a protocol reference, or
  dose-like text in patient copy.
