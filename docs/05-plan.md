# 05 — Plan

How v1 gets from a scaffold to 25 published conditions. Supersedes the earlier standalone
plan document, which was written before the version scheme was settled and is now retired.

Status: in development · Owner: KARTIK H · Last revised: 2026-12-23

---

## Version scheme

| | What it is | State |
|---|---|---|
| **v0** | `Jagannatha-dev/HealthcareAI` — Flask, Oracle, RandomForest over generated data, sixteen content CSVs | Never deployed |
| **Review layer** | `kartik-h6/Healthcare-AI` — my fork of v0. 11 issues, 6 pull requests, 2 merged | A record of review, not a version |
| **v1** | This repository — built from scratch against `00-product-requirements.md` | In development |

---

## 1. The v0 audit

Why v1 exists at all. Verified against the repository, not its README.

| Claim in v0's README | What the code does |
|---|---|
| "AI Healthcare Chatbot" | Regex matching and CSV lookups. A repo-wide search for `openai`, `gemini`, `gpt`, `llm`, `api_key` returns nothing. No model of any kind |
| "Trained Machine Learning model" | RandomForest, 500 trees, 221 binary symptom columns, 100 labels, 48,000 rows — produced by `ml/dataset_generator.py` at seed 42 |
| "Structured healthcare datasets" | Training data inflated by randomly adding up to three valid symptoms per patient at p=0.40 and removing one at p=0.05 |
| "Evaluation" | `ml/evaluate.py` cannot run: it reads a `prognosis` column and `ml_model/model.pkl`; the trainer writes `Disease` and `models/disease_model.pkl` |

Other findings, ordered by cost in an interview:

- **Credentials committed.** `config.py` hardcoded `SECRET_KEY` and the Oracle password in version control.
- **Oracle Database.** Unrunnable by anyone without a local XE instance, for a project this size.
- **No model committed.** A fresh clone cannot predict anything until training is re-run.
- **Hygiene.** 14 `.pyc` files committed, two zero-byte files, a four-line stub duplicating the real trainer, no `.gitignore`, no tests, no LICENSE.
- **Provenance.** The application code is authored by another person; the contribution was review and documentation.

**What v0 got right:** the content taxonomy. Sixteen CSVs covering diet, exercise, medicine, specialist, prevention, severity, lab tests, emergency level, causes, complications, diagnosis, risk factors and treatment. The instinct — that a patient needs care navigation, not a label — is correct, and it is what v1 builds on.

## 2. What the review layer established

The fork is not a version; it is the evidence that the problems above were identified before
v1 existed. Eleven issues, six pull requests, two merged.

Four security findings with reproduction detail — hardcoded credentials, plaintext admin
password comparison, absent session-cookie flags, no password policy — plus a 500-error bug,
a licensing gap, a hygiene fix, a deployment-readiness checklist, a product-direction
argument (issue #7) and a regulatory analysis (issue #15).

Issues #7 and #15 are the two load-bearing arguments of v1: escalate to a clinician rather
than diagnose, and keep the claim narrow enough to stay educational. v1 implements a
position taken before v1 existed.

---

## 3. Milestones

Nine weeks at a realistic part-time pace alongside the M.Pharm. Each phase ends with
something showable, so stopping early still leaves a finished thing.

| Phase | Weeks | Deliverable | Done when |
|---|---|---|---|
| **0 · Foundations** | 1 | Repository, FastAPI skeleton, environment config, LICENSE, `.gitignore`, CI running lint, the content gate and tests | A stranger clones it and runs it in one command; no secret in the history |
| **1 · Content model** | 2–3 | Schema, source registry, validator, 25 conditions populated end to end after a five-condition pilot | The gate passes on 25 conditions; every claim resolves to a source with an edition and year |
| **2 · Triage** | 4 | Rule table populated from a published protocol, four tiers, 50 vignettes, pytest suite | Zero missed emergencies across the vignette set; specificity measured and recorded |
| **3 · Retrieval** | 5–6 | Weighted overlap ranking with matched and unmatched symptoms; the classifier stays retired | recall@3 measured on 100 labelled vignettes |
| **4 · Interface** | 7 | Intake, result page, PDF export, keyboard accessible, bilingual | Axe scan clean, keyboard-only pass complete, a non-technical person completes intake unaided |
| **5 · Governance** | 8 | Review queue, audit log, DPDP data note, safety case, labelling document | Every published row has a `review_event`; labelling and data note written |
| **6 · Write-up** | 9 | Evaluation report, README rewrite, demo script | A pharmacy academic and a software engineer both understand the project from the README alone |

**Phase 0 is complete.** Phases 1–2 are the critical path: content sourcing is slower than
code, and the triage rules cannot be written without a protocol.

### Deferred past v1

Real items, recorded so they do not quietly disappear:

| Item | Why deferred | Cost of the debt |
|---|---|---|
| **Kannada rendering** | English-first decided in `adr/ADR-0003`; operators are HCPs who read English | The language half of the comprehension gap stays open. A student handing output to a Kannada-speaking patient still translates on the spot |
| **Alembic migrations** | `create_all` is adequate until the schema stabilises | The first schema change after real data exists will need a manual migration |
| **Vignette set as a maintained artefact** | Needs 50 triage and 100 retrieval vignettes written by hand | Without it, the evaluation table is a plan rather than a measurement |

---

## 4. Evaluation

Every accuracy figure derived from generated data is deleted. These replace it.

| Metric | Method | Target | What it proves |
|---|---|---|---|
| Verified content coverage | Published content blocks resting on a non-placeholder source, over all required fields for 25 conditions | 100% | The citation guarantee is real, not decorative |
| Red-flag sensitivity | 50 hand-written vignettes including at least 12 emergencies | Zero missed emergencies | The safety-critical path works — the only metric where a miss is unacceptable |
| Red-flag specificity | Same vignettes; false escalations among benign cases | Under 15% | The engine is not simply escalating everything to be safe |
| Retrieval recall@3 | 100 vignettes labelled with a plausible condition set | Above 0.85 | The candidate list is useful, measured honestly |
| Refusal correctness | Paediatric, pregnancy, dosing request, free-text input | 100% | The boundaries hold under pressure |
| Latency | p95 on the intake endpoint, local, no cache | Under 300 ms | Fast because it is simple, and the reason can be stated |
| Accessibility | Automated axe scan plus a keyboard-only pass | No critical violations | Usable by the people who need it most |

Publish the results table in the README with the vignette set in the repository. Then
"how accurate is it" has a better answer than a number: a measurement plan, a known
limitation, and the artefacts to check both.

---

## 5. Risks

| Risk | What it looks like | Handling |
|---|---|---|
| Content sourcing runs long | Three weeks on 25 conditions, then week five and you are on condition nine | Pilot five fully before touching the other twenty. If five takes ten days, cut to twelve and say so |
| No clinical reviewer available | Content stays draft forever and the project stalls | Keep `status: draft` and say so publicly. A draft-labelled sourced claim is honest; an unreviewed one presented as reviewed is not |
| Scope creep back to prediction | Someone suggests an LLM diagnosis feature | `00-product-requirements.md` lists the refusals. Point at it |
| Regulatory ambiguity | Uncertainty about whether this is a medical device | Keep the claim to triage and education, keep behaviour consistent with it, take advice before describing it as clinical software |
| The v0 chatbot question | An interviewer asks why v0 called it AI | Answer plainly: keyword matching, wrongly labelled, corrected in v1. Owning it is stronger than defending it |
| Solo, part-time, and a degree | The project stalls behind coursework | Phase 0 is done and every phase is independently showable. A stalled project with 8 published conditions beats an abandoned one with 25 planned |

---

## 6. Open decisions

Both block Phase 1. Neither is a coding decision, which is why they are recorded here rather
than resolved silently.

### OPEN DECISION 1 — the 25 conditions

**Status:** not decided. **Blocks:** Phase 1. **Decides:** everything downstream.

Selection criteria, in order:

1. Burden in Indian primary care — prevalence and the share of outpatient encounters.
2. Coverage by an accessible, citable reference — ICMR STG or a national programme, not a
   textbook paragraph.
3. Chronic conditions first. The comprehension gap is worst in long-term management, and a
   chronic condition justifies patient-education content.
4. At least three conditions where a red flag is genuinely life-saving, so the triage layer
   is exercised rather than decorative.
5. Exclude anything requiring dosing detail to be useful. The no-dose rule is absolute.

Fill in and commit. The list is the scope; nothing outside it is published.

| # | Condition | Body system | Reference identified | Notes |
|---|---|---|---|---|
| 1 | | | | |
| 2 | | | | |
| 3 | | | | |
| 4 | | | | |
| 5 | | | | |
| … | | | | |
| 25 | | | | |

### DECISION 2 — language ordering — RESOLVED

**Decided 2026-12-23: English first.** Content authored and published in English; Kannada
deferred to a post-Phase 5 item, not cancelled. Full reasoning in
`adr/ADR-0003-language-ordering.md`.

The options below are kept as the record of what was weighed.

The comprehension gap is partly a language gap, so this is a product decision rather than a
localisation chore. Three options, with what each costs:

| Option | What it means | Cost |
|---|---|---|
| **English first** | Author in English, translate after the 25 conditions are stable | Faster to Phase 1; risks English-shaped sentences that translate badly, and delays the thing that makes the tool useful |
| **Kannada first** | Author in Kannada, treat English as the second rendering | Forces plain language at the source, matches the intended audience, slows authoring and needs a reviewer fluent in written Kannada |
| **Simultaneous** | Both from the first condition, reviewed together | Highest quality; roughly doubles content review time per condition |

Whichever is chosen, record it in `DECISIONS.md` with the rejected options, and make it
constrain Phase 4 rather than being retrofitted after the UI is built.

---

## 7. Adopted from PMAS

`PMAS` is the closest analogue in this account — a pharmacist-authored clinical software
project with documentation that governs the code. These are the practices worth carrying
over, and they are why this repository looks the way it does.

| Practice | Where it came from | How it lands in v1 |
|---|---|---|
| **Numbered, hyphenated docs** (`00-product-requirements.md` … `15-labelling.md`) | `PMAS/docs/` | `docs/00`–`06`. `Knowledge_OS/DECISIONS.md` already notes this convention is right for code projects |
| **ADRs with Status / Date / Decided by** | `PMAS/docs/adr/ADR-001` | The two open decisions above become `docs/adr/` entries once settled |
| **A fixed intended-use statement, and hard feature constraints that follow from it** | `PMAS/docs/14`, `ADR-002` | The refusal list in `00-product-requirements.md` §"What v1 refuses to do" |
| **Clinical feature change control in CONTRIBUTING** | `PMAS/CONTRIBUTING.md` | A PR must not add diagnosis, dosing, or a predictive claim. Still to be written for v1 |
| **A status banner that states what is not working** | `PMAS/README.md` | Already adopted: v1 states it is not validated, not a device, not for patients |
| **"Every figure below is verifiable in this repository"** | `PMAS/README.md` | The evaluation table above is the v1 version of that promise |
| **AI usage disclosure** | `PMAS/docs/11-ai-usage-disclosure.md` | Still to be written for v1. This project is AI-directed; saying so plainly is stronger than leaving it implied |
| **A reference library that records what was rejected, not only what was adopted** | `PMAS/docs/13` | `03-references.md` covers adoption; add a "rejected sources and why" section |
| **Labelling: the exact wording a user must see** | `PMAS/docs/15` | The limitation notice in `app/services/content.py` should become a reviewed artefact, not a string |
| **A demo script** | `PMAS/docs/12-demo-script.md` | Needed for a viva or department presentation. Still to be written |
| **Verified by execution, not by reading the diff** | `PMAS/CONTRIBUTING.md` | The gate plus 17 tests, and a rule that a claim in the README has a command behind it |
| **Versioned migrations** | `PMAS` (5 migrations) | v1 uses `create_all` today. Alembic before Phase 5 |
| **One product name, versions tracked internally** | `PMAS/CHANGELOG.md` | Worth considering: "HealthcareAI" as the product, v1 as the internal version. A version number in the product name ages badly |

Two practices deliberately **not** carried over at this stage: per-source rate limiting and
timing-attack hardening. Both matter for a service with accounts; v1 has anonymous sessions
and no authentication, so neither has an attack surface yet. Revisit if that changes.

---

## 8. Definition of done for v1

- 25 conditions published, each with every claim on a verified source.
- Zero missed emergencies across 50 vignettes; specificity recorded.
- recall@3 above 0.85 on 100 labelled vignettes.
- 100% correct refusal on out-of-scope input.
- The gate green in CI on the final commit.
- Labelling, DPDP data note, AI usage disclosure and safety case written.
- A pharmacy academic and a software engineer both understand the project from the README
  alone, without opening the code.

The measure is simple: someone opening the repository should see what was built, why each
clinical statement is there, what it refuses to do, and how it is known to work. v0 answers
none of those four.
