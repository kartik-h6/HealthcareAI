# Decisions

> Why this system is built the way it is.
> Each entry records a decision, the reasoning, and what it replaced.
> A living document. Git history is the complete record.
>
> Format borrowed from `Knowledge_OS/DECISIONS.md`: **Decision / Why / Rejected / Source**.

---

## Versions

### v0 is v0, not "v1"

**Decision.** The original project is v0. My fork of it is a review layer, not a version.
This repository is v1.
**Why.** v0 was a skeleton that never deployed. Calling it v1 would credit it with a
release it never had, and would make this repository v2 — a number that implies an
increment rather than a rebuild.
**Rejected.** Numbering the rebuild v2, which is what the first draft of the plan did.
**Source.** `README.md`, `docs/00-product-requirements.md`.

## Product

### Escalate instead of diagnose

**Decision.** The system returns a triage tier and candidate conditions, never a diagnosis.
**Why.** A symptom-to-disease predictor cannot be made safe by adding a disclaimer, because
the output itself is the harm: a label invites a person to act on it. A triage tier is the
narrowest useful output, and the one a pharmacist is qualified to reason about.
**Rejected.** A predicted disease with a confidence score, as v0 did.
**Source.** `app/schemas.py`, `app/services/content.py`.

### 25 conditions, not 100

**Decision.** Publish 25 fully sourced conditions. Import v0's 100 as drafts only.
**Why.** Breadth is what makes a student project look like a dataset; depth is what makes it
look like a product. A condition is either sourced and reviewed or it is not published.
**Rejected.** Importing all 100 as published content, which would have rebuilt v0's shape.
**Source.** `docs/00-product-requirements.md`, `docs/06-content-import.md`.

### The claim has to be the right one

**Decision.** The project's public claim is review, audit and content design — not
authorship of a classifier.
**Why.** Two of twenty-five commits on the earlier fork are mine, both documentation. The
review record — eleven issues, four security findings — is checkable and is the stronger
claim.
**Rejected.** Presenting v1 as a continuation of v0's application.
**Source.** `README.md`.

## Method

### No classifier

**Decision.** Candidate conditions are ranked by weighted symptom overlap, not predicted by
a model.
**Why.** v0's accuracy was measured against data produced by the same generator that
produced the training set. It measured the generator. An overlap score can be explained to
a clinician line by line, which is worth more than a number nobody trusts.
**Rejected.** Retraining the RandomForest on the same data.
**Source.** `app/services/retrieval.py`.

### Rules are data

**Decision.** Red-flag thresholds live in content YAML with a `protocol_ref` each.
**Why.** Changing a threshold is a content review with a citation, not a code change. It
also means a clinician can review the rules without reading Python.
**Rejected.** Hardcoded thresholds in the engine.
**Source.** `app/services/triage.py`, `content/conditions/_example.yml`.

### Citation as an invariant

**Decision.** The validator runs in CI and fails the build on an unsourced published claim.
**Why.** Stated as policy it is a promise; enforced in CI it is a property. Coverage is
computed from verified, non-placeholder sources only.
**Rejected.** A convention documented in the README and checked by nobody.
**Source.** `scripts/validate_content.py`, `.github/workflows/ci.yml`.

### No LLM in the request path

**Decision.** No model generates clinical text at request time.
**Why.** A generated sentence cannot carry a per-claim citation, and an uncited clinical
sentence is the exact thing this project exists to avoid.
**Rejected.** An "AI chatbot" over the content. v0 had one; it was regex matching over CSVs
with no model involved, presented as AI.
**Source.** `docs/01-tech-stack.md`.

## Safety

### No dose, ever

**Decision.** No strength, frequency or duration of any medicine, in any form.
**Why.** Dosing is the fastest route from a helpful tool to a harmful one, and it is outside
what a patient-education tool should ever assert.
**Rejected.** "General dosing guidance" with a disclaimer.
**Source.** `scripts/validate_content.py`.

### Special populations route out

**Decision.** Under-18, pregnancy, and known renal or hepatic impairment get a clinician
message instead of a triage result.
**Why.** The evidence base and the risk profile differ enough that a general path is not
defensible for them.
**Rejected.** Adding age-band weights to the general path.
**Source.** `app/services/content.py`, `app/services/triage.py`.

### Internal deployment only

**Decision.** `deployment_scope` defaults to `internal`.
**Why.** A departmental teaching tool carries little regulatory weight; the same code on a
public URL advising patients does not. The default is a reminder, not a control.
**Rejected.** A public demo deployment.
**Source.** `app/config.py`, `docs/01-tech-stack.md`.

### English first, Kannada deferred

**Decision.** Content is authored, reviewed and published in English. A Kannada rendering is
a post-Phase 5 item, not a cancelled feature.
**Why.** v1's operators are M.Pharm students and faculty, who read English. The patient is the
subject of the content, not the operator. Single-language review is what makes 25 conditions
achievable in the time available.
**Rejected.** Kannada first, which would slow authoring and need a Kannada reviewer per
condition for users who do not need it; simultaneous authoring, at roughly double the review
cost; and unreviewed machine translation, which is worse than English a student understands.
**Source.** `docs/adr/ADR-0003-language-ordering.md`.

## Content

### Import as drafts, never as published

**Decision.** v0's CSVs were imported at `status: draft` against a placeholder source.
**Why.** v0 recorded no reference for any statement it made. Importing it as published would
have manufactured a citation trail that does not exist.
**Rejected.** Importing with a plausible-looking reference list, or importing only the
fields that happened to look sourced.
**Source.** `scripts/import_v0_content.py`, `docs/06-content-import.md`.
