# HealthcareAI v1

**Symptom triage and patient education for a defined condition set, in which every
clinical statement shown to a user is tied to a cited source, and the system is designed
to escalate to a clinician rather than to diagnose.**

An educational and research tool for the Department of Pharmacy Practice, M.Pharm
(Pharmacy Practice). Not a medical device. Not clinically validated. Not medical advice.

---

## Documents

| | |
|---|---|
| [`docs/00-product-requirements.md`](docs/00-product-requirements.md) | The product requirements: the question, the gap, the user, the refusals, the success criteria |
| [`docs/01-tech-stack.md`](docs/01-tech-stack.md) | What it is built with, what was rejected and why |
| [`docs/02-guidelines.md`](docs/02-guidelines.md) | Engineering, content, clinical-safety and honesty rules |
| [`docs/03-references.md`](docs/03-references.md) | The evidence hierarchy and how a claim gets a source |
| [`docs/04-glossary.md`](docs/04-glossary.md) | One system, one set of words |
| [`docs/DECISIONS.md`](docs/DECISIONS.md) | Decision / Why / Rejected / Source |
| [`docs/05-plan.md`](docs/05-plan.md) | The v0 audit, milestones, evaluation targets, risks, and the two open decisions |
| [`docs/06-content-import.md`](docs/06-content-import.md) | What came across from v0, what did not, and the path to 25 published conditions |
| [`docs/07-system-lock.md`](docs/07-system-lock.md) | **The locked system** — what is frozen, what is settled, what is still open |
| [`docs/08-ai-usage-disclosure.md`](docs/08-ai-usage-disclosure.md) | How this project is built, stated plainly |
| [`docs/09-labelling.md`](docs/09-labelling.md) | The exact wording a user must see |
| [`docs/10-worked-example.md`](docs/10-worked-example.md) | One condition sourced end to end: the procedure, the gaps, and what it cost |
| [`docs/adr/`](docs/adr/) | ADR-0001 clinical scope; ADR-0002 ranking without a classifier |

---

## Version history

Three things sit behind this repository, and the difference between them matters.

| | What it is | State |
|---|---|---|
| **v0** | `Jagannatha-dev/HealthcareAI` — the original skeleton: Flask, an Oracle backend, a RandomForest symptom classifier over generated data, sixteen content CSVs | Never deployed. Kept as the reference for what not to do |
| **Review layer** | `kartik-h6/Healthcare-AI` — my fork of v0, where I raised 11 issues and 6 pull requests against it | Not a product version. A record of review and documentation |
| **v1** | This repository — built from scratch against the PRD in `docs/00-product-requirements.md` | In development |

v0 predicted a disease from a list of symptoms using a RandomForest trained on 48,000
generated rows, and reported the resulting accuracy. That accuracy measured the
generator, not medicine, and it handed a user a disease label with no instruction about
what to do next.

v1 moves the claim to something that can be defended:

| | v0 | v1 |
|---|---|---|
| Output | A predicted disease and a confidence score | A triage tier, then conditions worth discussing with a clinician |
| Data | 48,000 synthetic rows from a generator with seed 42 | No training data. A curated content set, each claim sourced |
| Method | RandomForest classifier | Red-flag rules from a published protocol + transparent weighted overlap |
| Evidence | Accuracy on self-generated data | A source registry, a CI gate, and a measurement plan |
| Failure mode | Confidently wrong, silently | Escalates, or says it does not cover the case |
| Scope | 100 conditions, shallow | 25 conditions, complete and sourced |

**The design decisions that matter:**

- **A red flag suppresses everything else.** If a rule fires, the user sees the
  escalation and nothing more — no candidate conditions, no self-care content. A system
  that tells someone with chest pain about their diet is worse than useless.
- **No dose, strength, frequency or duration of any medicine, ever.** The validator
  fails the build on dose-like text in patient-facing content.
- **Special populations are referred, not triaged.** Under-18 routes out before the
  engine runs.
- **The response model cannot express a diagnosis.** `TriageResponse` has no field that
  could hold one. The boundary is structural, not editorial — and there is a test that
  asserts it.

---

## Quickstart

```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt

cp .env.example .env          # local settings; .env is gitignored
python scripts/seed.py        # load content/ into SQLite
python scripts/validate_content.py

uvicorn app.main:app --reload
```

Open http://127.0.0.1:8000 — API docs at `/docs`, health check at `/healthz`.

```bash
pytest -q            # 17 tests
ruff check .         # lint
```

---

## The citation gate

This is the part of the project worth reading.

`scripts/validate_content.py` runs in CI on every push. It fails the build when:

- a published clinical claim has no `source` attached,
- a claim points at a source id that is not in `content/sources.yml`,
- a **published** claim rests on a source still marked `placeholder: true`,
- a published claim rests on a superseded source,
- a red flag has no `protocol_ref` — rules must be traceable to a protocol,
- patient-facing text contains dose-like wording (`500 mg`, `twice daily`, `BD`, …),
- a condition is marked published but one of its content blocks is not,
- the filename does not match the slug.

```
$ python scripts/validate_content.py
====================================================================
CONTENT VALIDATION
====================================================================
  sources registered      : 0
  condition files         : 0  (target 25)
  published conditions    : 0
  content blocks          : 0
  blocks with a source    : 0  (0%)

PASSED — every published claim resolves to a source.
note: 25 conditions still to publish.
```

A citation is not a claim in a README; it is an invariant the build enforces. The
validator ships with two tests that prove it fails when it should — one publishes a
condition on a placeholder source, one slips `500 mg twice daily` into patient text.
Both must exit non-zero.

---

## Layout

```
app/
  main.py              FastAPI app, routers, lifespan
  config.py            settings from environment (no secrets in source)
  db.py                engine, session, init_db
  models.py            content model: condition, symptom, red_flag, content_block, source, review_event
  schemas.py           request/response contracts
  services/
    triage.py          red-flag engine — rules are data, never hardcoded
    retrieval.py       weighted overlap ranking, harmonic mean of two coverages
    content.py         response assembly and the two safety boundaries
  routers/             intake, content, health
  templates/           server-rendered pages
content/
  sources.yml          the evidence registry
  conditions/          one YAML per condition (_example.yml is a template, not loaded)
  schema/              JSON Schema for a condition file
scripts/
  validate_content.py  the CI gate
  import_v0_content.py one-time import of the v0 CSVs
  seed.py              content → database
docs/                  00 PRD … 09 labelling, DECISIONS, adr/
CHANGELOG.md  SECURITY.md  CONTRIBUTING.md  LICENSE  README.md
tests/                 engine, retrieval, refusal, and the gate itself
```

---

## Status

| Phase | State |
|---|---|
| 0 · Foundations — repo, config, CI, citation gate, triage and retrieval engines | **done** |
| 1 · Content — schema, source registry, 25 conditions sourced end to end | **100 drafts imported; 1 sourced as the worked example** |
| 2 · Triage — rule table populated from a published protocol, 50-vignette suite | engine ready, rules pending |
| 3 · Retrieval — recall@3 on 100 labelled vignettes | engine ready, evaluation pending |
| 4 · Interface — intake form, result page, PDF export, accessibility, second language | index page only |
| 5 · Governance — review queue, audit log, DPDP data note, safety case | labelling, AI disclosure, security policy, contributing and ADRs written; review queue and data note pending |
| 6 · Write-up — evaluation report | — |

**The content is imported but mostly unsourced.** v0's clinical CSVs were converted into 100
draft condition files by `scripts/import_v0_content.py`. v0 recorded no reference for any
statement it made, so every imported claim points at a single placeholder entry in
`content/sources.yml`, and the validator reports **1% verified coverage** — six blocks out of
699, all of them in one condition.

That one condition is the worked example: Type 2 Diabetes Mellitus, built against two ICMR
references opened and read. It is deliberately thinner than v0's version of the same
condition, because it says only what the sources say.
[docs/10-worked-example.md](docs/10-worked-example.md) records the procedure and what it cost.
Nothing here is publishable until a reviewer signs it off.

---

## Contributing content

1. Copy `content/conditions/_example.yml` to `<slug>.yml`.
2. Add every reference you use to `content/sources.yml` first — edition and year
   included, because guidance changes and a reviewer may check.
3. One claim, one source. Do not cite a page range for a whole condition; cite the
   specific statement. Where the source is silent, leave the field out and the UI says
   "not covered". An empty field is honest; a guessed one is not.
4. Run `python scripts/validate_content.py` before committing. It reports two numbers:
   blocks with a source id, and blocks with a *verified* (non-placeholder) source. Only
   the second one counts.
5. A condition reaches `status: published` only after a reviewer has signed it off, with
   the date recorded in `last_reviewed_on`.

---

## Prior work

An earlier team project I reviewed and contributed documentation to — 11 issues raised,
6 pull requests, 2 merged. v1 is a ground-up rewrite: no code carried over.
The content taxonomy follows that project's schema.

## License

MIT. See [LICENSE](LICENSE) — including the notice at the end, which is part of it.
