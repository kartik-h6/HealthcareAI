# Changelog

All notable changes to HealthcareAI v1. The product name is **HealthcareAI**; `v1` is an
internal version, tracked here rather than in the name.

Format follows [Keep a Changelog](https://keepachangelog.com/). Dates are the dates the
change landed on `main`.

## [Unreleased]

### Decided
- **Language ordering: English first.** Content authored and published in English; Kannada
  deferred to a post-Phase 5 item rather than cancelled. `docs/adr/ADR-0003`.

### Added
- **The first fully sourced condition.** Type 2 Diabetes Mellitus, built against two ICMR
  references opened and read: the 2022 Standard Treatment Workflow and the 2018 management
  guidelines. Six content blocks now rest on verified sources; coverage moved from 0% to 1%.
  `docs/10-worked-example.md` records the procedure, what is deliberately missing, and what it
  cost.

### Planned
- The 25-condition scope decision (`docs/07-system-lock.md` §5.1) — deferred by the author

---

## [v1.0.0-dev] — 2026-12-23

### Added
- **System lock.** `docs/07-system-lock.md` records the frozen identity, architecture,
  conventions and safety rules, the two open decisions, and the change-control process.
- **Governance documents:** `CHANGELOG.md`, `SECURITY.md`, `CONTRIBUTING.md` with clinical
  feature change control, `docs/08-ai-usage-disclosure.md`, `docs/09-labelling.md`.
- **ADRs:** `ADR-0001` clinical scope and diagnostic boundary; `ADR-0002` candidate ranking
  without a classifier.
- **Plan:** `docs/05-plan.md` — the v0 audit, milestones, evaluation targets, risks, and the
  two open decisions. Supersedes the standalone plan document, now retired.
- **Reference library:** a "rejected sources" section in `docs/03-references.md`.

### Changed
- **Version scheme settled.** v0 is the original project, the fork is a review layer, this
  repository is v1. Applied through `app_name`, the package name, the placeholder source
  (`src-v0-unsourced`) and `scripts/import_v0_content.py`.
- **Document conventions** now follow `PMAS/docs/`: numbered, hyphenated, in `docs/`.
- **`DECISIONS.md`** rewritten in the Decision / Why / Rejected / Source format used in
  `Knowledge_OS`.
- **Design tokens** adopted from `digital-setup`: `#020617` / `#0f172a` / `#94a3b8` /
  `#e2e8f0`, with Space Grotesk, Outfit and Noto Sans Kannada.

### Removed
- `ATTRIBUTION.md`, replaced by a three-line prior-work note in the README.

---

## [v1.0.0-dev] — 2026-12-23

### Added
- **Product documents:** `00-product-requirements`, `01-tech-stack`, `02-guidelines`,
  `03-references`, `04-glossary`, `06-content-import`.
- **Content import.** `scripts/import_v0_content.py` converts v0's clinical CSVs into 100
  draft condition files — 700 content blocks, 688 symptom links, 171 symptom terms.
- **Content kinds** extended with `medicine`, `severity` and `when_to_seek_care`.

### Changed
- **The gate now reports two numbers:** blocks with a source id, and blocks with a verified
  non-placeholder source. Coverage is computed from the second, so it reads 0% — the honest
  figure, since v0 recorded no references.

---

## [v1.0.0-dev] — 2026-12-20

### Added
- **Initial scaffold**, rebuilt from scratch: FastAPI application, SQLAlchemy content model,
  red-flag triage engine, weighted-overlap retrieval, server-rendered interface.
- **The content gate** — `scripts/validate_content.py`, failing the build on an unsourced
  published claim, a placeholder behind a published claim, a red flag without a
  `protocol_ref`, or dose-like text in patient-facing content.
- **17 tests** covering escalation, refusal, ranking, citation and the gate itself.
- **CI** running ruff, the gate and the suite.
- **MIT licence**, with a not-medical-advice notice as part of it.

### Notes
- Content ships empty by design: 0 of 25 conditions, rather than invented ones.
