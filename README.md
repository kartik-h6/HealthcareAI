# HealthcareAI v2

**Symptom triage and patient education for a defined condition set, in which every
clinical statement shown to a user is tied to a cited source, and the system is designed
to escalate to a clinician rather than to diagnose.**

An educational and research tool for the Department of Pharmacy Practice, M.Pharm
(Pharmacy Practice). Not a medical device. Not clinically validated. Not medical advice.

---

## What this is, and what it deliberately is not

v1 of this project predicted a disease from a list of symptoms using a RandomForest
trained on 48,000 generated rows, and reported the resulting accuracy. That accuracy
measured the generator, not medicine, and the system handed a user a disease label with
no instruction about what to do next.

v2 moves the claim to something that can be defended:

| | v1 | v2 |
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
  import_v1_content.py one-time import of the earlier project's CSVs
  seed.py              content → database
tests/                 engine, retrieval, refusal, and the gate itself
```

---

## Status

| Phase | State |
|---|---|
| 0 · Foundations — repo, config, CI, citation gate, triage and retrieval engines | **done** |
| 1 · Content — schema, source registry, 25 conditions sourced end to end | **100 drafts imported, 0 sourced** |
| 2 · Triage — rule table populated from a published protocol, 50-vignette suite | engine ready, rules pending |
| 3 · Retrieval — recall@3 on 100 labelled vignettes | engine ready, evaluation pending |
| 4 · Interface — intake form, result page, PDF export, accessibility, second language | index page only |
| 5 · Governance — review queue, audit log, DPDP data note, safety case | models ready |
| 6 · Write-up — evaluation report | — |

**The content is imported but unsourced.** The earlier project's clinical CSVs were
converted into 100 draft condition files by `scripts/import_v1_content.py`. That project
recorded no reference for any statement it made, so every imported claim points at a
single placeholder entry in `content/sources.yml`, and the validator reports **0% verified
coverage**. Nothing imported is publishable. The path from 100 unsourced drafts to 25
sourced, reviewed conditions is described in [docs/CONTENT-IMPORT.md](docs/CONTENT-IMPORT.md).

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
6 pull requests, 2 merged. v2 is a ground-up rewrite: no code or content carried over.
The content taxonomy follows that project's schema.

## License

MIT. See [LICENSE](LICENSE) — including the notice at the end, which is part of it.
