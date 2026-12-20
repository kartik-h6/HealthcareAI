# Attribution

This file records who did what, because the claim on a portfolio has to match the
record. Every item below is checkable at the links given.

---

## 1. The earlier project

**HealthcareAI — Multi-Disease Prediction & Recommendation System**
https://github.com/Jagannatha-dev/HealthcareAI
Author: Jagannatha-dev

A Flask application combining a RandomForest symptom classifier, an Oracle Database
backend, an admin panel and sixteen disease-information CSV datasets. The application
itself — the models, routes, templates and content schema — is the original author's
work. This repository began as a copy of it, which is preserved in the commit history
rather than deleted.

---

## 2. The v2 author's contribution to v1

The contribution to v1 was **review, audit and documentation**, not authorship of the
application. It is visible in the original repository as 11 issues and 6 pull requests,
two of which were merged, producing 2 of the 25 commits on that project's main branch.

### Issues raised

| # | Opened | State | Title |
|---|---|---|---|
| 2 | 2026-09-25 | closed | Git diagram |
| 3 | 2026-09-30 | open | Security: Hardcoded credentials in `config.py` — move to environment variables |
| 4 | 2026-09-30 | open | Add `.gitignore` — `__pycache__` and `.pyc` files are committed |
| 5 | 2026-09-30 | open | Add a LICENSE file |
| 7 | 2026-09-30 | open | Product direction: position as HCP decision-support rather than patient-facing symptom checker |
| 8 | 2026-09-30 | open | Security: Add session cookie hardening (HttpOnly, SameSite) |
| 9 | 2026-09-30 | open | Security: Enforce minimum password length on registration |
| 11 | 2026-09-30 | open | Deployment readiness: code changes needed before hosting |
| 13 | 2026-09-30 | open | Bug: `/admin` renders a missing template — 500 error |
| 14 | 2026-09-30 | open | Security: Admin passwords stored and compared in plaintext |
| 15 | 2026-11-10 | open | Regulatory note (India): symptom-based prediction under CDSCO MDSW guidance |

Four of these are security findings with reproduction detail: hardcoded `SECRET_KEY` and
database password in version control (#3), plaintext comparison of admin passwords (#14),
absent session-cookie flags (#8), and no minimum password length (#9). One is a
functional bug (#13), one a licensing gap (#5), one a repository-hygiene fix (#4), one a
deployment-readiness checklist (#11).

### Pull requests

| # | Opened | State | Title | Size |
|---|---|---|---|---|
| 6 | 2026-09-30 | open | Credentials to env vars, `.gitignore`, remove committed bytecode | +218 / −114, 19 files |
| 10 | 2026-09-30 | **merged** 2026-11-10 | Setup and installation instructions in README | +305 / −223 |
| 12 | 2026-09-30 | **merged** 2026-11-10 | `DEPLOYMENT.md` — hosting guide | +119 / −0 |
| 16 | 2026-11-10 | open | India regulatory note (CDSCO MDSW) | +68 / −0 |
| 17 | 2026-12-20 | open | "Create Reference" — stray, to be closed | +1 / −0 |

Merged commits on that project's main: `170427d` (README setup) and `1cc7f28`
(`DEPLOYMENT.md`), both authored KARTIK H, out of 25 commits total.

Note for accuracy: PR #6 remained unmerged, and the credential problem it addresses was
later fixed independently by the original author in PR #1 on 2026-12-20. The finding was
raised first; the fix that landed was not this one.

### The two arguments that shaped v2

Issue **#7** (2026-09-30) argued the system should be positioned as clinician
decision-support rather than a patient-facing symptom checker. Issue **#15** (2026-11-10)
set out the Indian regulatory position for software of this kind under CDSCO's medical
device software guidance.

Those are the two load-bearing arguments of v2: escalate to a clinician instead of
diagnosing, and keep the claim narrow enough that the tool stays an educational one. v2
is the implementation of a position reached before v2 existed.

---

## 3. What carried over from v1

- **The content schema.** The sixteen CSVs — diet, exercise, medicine, specialist,
  prevention, severity, lab tests, emergency level, causes, complications, diagnosis,
  risk factors, treatment — identified correctly what a patient needs alongside a
  condition. That field list is the seed of `content/conditions/` and the `content_block`
  table. The values have not been carried over: they need sources and review, which the
  original set did not carry.
- **The PDF report approach**, to be reworked from `services/pdf_service.py` in Phase 4.
- **`DEPLOYMENT.md`**, written in PR #12, retained in this repository — but written for
  the v1 stack (Oracle XE, Flask) and now out of date for v2.

## 4. What is new in v2

- The content model and its source registry, including the per-claim citation
  requirement.
- The red-flag triage engine, and the decision to escalate rather than diagnose.
- The retrieval scoring, replacing the classifier.
- The content validator and the CI gate.
- The structural refusal contract in `app/schemas.py`.
- The test suite.

## 5. What was deliberately dropped

The RandomForest classifier and the synthetic dataset generator are not part of v2.
Training on 48,000 rows produced by a generator and reporting the resulting accuracy
measures the generator, not medicine. The classifier is documented in the earlier history
as a negative result rather than removed from the record.

The "AI Healthcare Chatbot" in v1 was regex matching over CSV files with no model
involved. It is not carried forward. Any question-answering surface added later must
retrieve from sourced content blocks and cite them.

## 6. Credit

The original author's work on the application and the content schema is acknowledged
above, as is the review contribution to it. The design, code and content of v2 are the
responsibility of KARTIK H.
