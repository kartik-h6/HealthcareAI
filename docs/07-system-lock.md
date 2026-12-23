# 07 — System lock

**Locked: 2026-12-23.** Result of a cross-repository review of v0, the review layer, this
repository, PMAS, digital-setup and Knowledge_OS. After this point, changing anything in
tier 1 or 2 requires an ADR in `docs/adr/`. Tier 3 is still open by design.

---

## What "locked" means here

| Tier | Meaning | To change it |
|---|---|---|
| **1 — Frozen** | Identity, scope, and the rules that cannot be relaxed | New ADR, superseding the old one. Never a quiet edit |
| **2 — Settled** | Architecture and conventions chosen against alternatives | New ADR with the alternative reconsidered |
| **3 — Unlocked** | Owner decisions not yet taken | Decide, then record in `DECISIONS.md` |

---

## 1. Frozen — identity and scope

### Version scheme

| | What it is | State |
|---|---|---|
| **v0** | `Jagannatha-dev/HealthcareAI` — Flask, Oracle, RandomForest over generated data | Never deployed. Reference only |
| **Review layer** | `kartik-h6/Healthcare-AI` — the fork; 11 issues, 6 PRs, 2 merged | A record of review, not a version |
| **v1** | This repository | In development |

### Product identity

The product is **HealthcareAI**. `v1` is an internal version, not part of the name.
This follows `PMAS/CHANGELOG.md`, which keeps a single product name and tracks versions
internally — a version number in a product name ages badly the moment there is a v2.

`app_name` currently reads "HealthcareAI v1" and the repository is `Healthcare-AI-v1`.
Both are cosmetic and neither blocks anything. Align them when it is convenient, not as a
priority. Recorded here so the inconsistency is deliberate rather than accidental.

### Scope

25 conditions, fully sourced and reviewed. 100 drafts exist as a queue to cull from.

### The refusals — frozen

- No diagnosis, differential diagnosis, or wording that reads as one.
- No dose, strength, frequency or duration of any medicine, in any form.
- No output for under-18, pregnancy, known renal or hepatic impairment.
- No free-text clinical input.
- No image or scan interpretation.
- No claim of clinical validation or regulatory approval.

Each is a product decision, not a limitation awaiting a fix. See
`adr/ADR-0001-clinical-scope-and-diagnostic-boundary.md`.

---

## 2. Frozen — architecture

| Layer | Locked choice |
|---|---|
| API | FastAPI + Pydantic, typed response models |
| ORM | SQLAlchemy 2.0 typed mappings; Alembic before Phase 5 |
| Store | SQLite in development, PostgreSQL in production |
| Templates | Jinja2, server-rendered, no build step |
| Styling | Hand-written CSS on the digital-setup design tokens |
| Config | pydantic-settings, `.env` ignored, `.env.example` committed |
| Tests | pytest; CI runs ruff, the content gate and the suite |
| Method | Weighted symptom overlap, no classifier |

Full reasoning and the rejected alternatives: `01-tech-stack.md`,
`adr/ADR-0002-candidate-ranking-without-a-classifier.md`.

---

## 3. Frozen — conventions

- **Documents** are numbered and hyphenated in `docs/`, following `PMAS/docs/`.
- **ADRs** live in `docs/adr/`, numbered `ADR-000N`, with Status / Date / Decided by.
- **`DECISIONS.md`** uses Decision / Why / Rejected / Source, following `Knowledge_OS`.
- **Glossary** exists and is authoritative; one system, one set of words.
- **Commits** are imperative, under 72 characters, one logical change each.
- **Nothing merges red.** ruff, the gate and the tests run in CI on every push.

---

## 4. Frozen — the rules that cannot be relaxed

1. **A claim publishes only on a verified source.** Enforced in CI. A placeholder source
   cannot back a published claim.
2. **A red flag suppresses everything else.** Escalation and candidate conditions never
   co-occur.
3. **The response model cannot express a diagnosis.** Structural, with a test asserting it.
4. **No dose, ever.** The gate rejects dose-like text.
5. **Special populations route out** before the engine runs.
6. **Internal deployment only.** `deployment_scope` defaults to `internal`.

---

## 5. Unlocked — two decisions

Neither is a coding decision. Both are recorded, not guessed.

### 5.1 The 25 conditions

**Owner: KARTIK H. Deferred by the author on 2026-12-23.** Does not block Phase 1: one
condition has been sourced end to end as the worked example — see `10-worked-example.md`.

A finding from this review, and the reason no shortlist is proposed: **the imported set is
structurally uniform.** All 100 conditions carry exactly the same seven content blocks and
between four and ten symptoms. Completeness therefore gives no signal for choosing between
them — every candidate looks equally finished, because the import was mechanical and v0's
content was template-shaped.

So the choice has to be clinical, and the criteria in `05-plan.md` §6 are the method:
Indian primary-care burden, an accessible citable reference, chronic-first, at least three
conditions with a genuinely life-saving red flag, and nothing that needs dosing to be
useful.

### 5.2 Language ordering — RESOLVED 2026-12-23

**Decided: English first.** Content authored, reviewed and published in English; Kannada
deferred to a later phase, not cancelled. Reasoning and the rejected alternatives in
`adr/ADR-0003-language-ordering.md`.

The deferred Kannada rendering is a real debt and appears in `05-plan.md` as a post-Phase 5
item. The bilingual font stack is already in the design tokens, so it is an addition rather
than a rebuild.

---

## 6. What the cross-repository review found

| Finding | Status |
|---|---|
| No `CHANGELOG`, `SECURITY`, `CONTRIBUTING`, AI-usage disclosure, labelling document or ADR directory, all of which PMAS has | **Fixed in this lock** |
| `03-references.md` carried a self-assigned TODO to record rejected sources | **Completed** |
| The imported content is structurally uniform, so it cannot inform the 25-condition choice | Recorded in §5.1 |
| `app_name` and the repository name carry a version suffix that PMAS's convention argues against | Recorded in §1, not changed |
| Review layer still has PR #6, #16 and #17 open upstream | **Yours to close** — see §8 |
| Portfolio has a working project-card pattern but v1 is not listed | Deliberate — listing waits for published content |
| `scripts/seed.py` uses `create_all`; no migrations | Accepted for now, Alembic before Phase 5 |

---

## 7. Governance added in this lock

- `CHANGELOG.md` — dated history, PMAS style
- `SECURITY.md` — reporting route and known posture
- `CONTRIBUTING.md` — including **clinical feature change control**
- `docs/08-ai-usage-disclosure.md` — how this project is built, stated plainly
- `docs/09-labelling.md` — the exact wording a user must see, as a reviewed artefact
- `docs/adr/ADR-0001`, `ADR-0002` — the two decisions that were already settled in code

---

## 8. Open outside this repository

- Close PR #17 (a file named "Reference", one line, no description) and PR #6 (superseded
  by the author's own PR #1) on the review layer, so the record reads as resolved.
- `kartik-h6/Healthcare-AI` cannot be made private: GitHub blocks a visibility change on a
  fork. **Closed as not possible, and moot** — the fork's entire content is upstream at
  `Jagannatha-dev/HealthcareAI`, which is public. Nothing is hidden by making the fork
  private and nothing is exposed by leaving it public. Archiving it is the only remaining
  option if it should stop looking active; deleting it would close the three open pull
  requests, which are the contribution record.
- Portfolio: add a card when there are published conditions. The pattern is
  `<p class="card__meta">Domain · Status</p>` then `<h3>`, in `projects.html`.

---

## 9. Change control from here

A change to tier 1 or 2 needs a new ADR stating what it replaces. A change to tier 3 needs a
`DECISIONS.md` entry once decided. Everything else — content, tests, docs prose — moves
under the normal rules in `02-guidelines.md`.
