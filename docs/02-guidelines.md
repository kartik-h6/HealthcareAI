# 02 — Guidelines

Rules that apply to every change. Where a rule is enforceable in code, it is enforced in
code and the enforcement is named.

---

## Engineering

**Commits.** Imperative subject under 72 characters. The body says what changed and why,
not how. One logical change per commit.

**Branches.** `main` is always green. Work happens on `feat/…`, `content/…` or `fix/…`
and arrives by pull request once there is more than one contributor.

**Before every push.** `ruff check .`, `python scripts/validate_content.py`, `pytest -q`.
All three run in CI on every push; a red CI is a stop, not a warning.

**Tests.** New behaviour gets a test. The two things that must never regress:

- a fired red flag suppresses candidate conditions,
- `TriageResponse` has no field able to hold a diagnosis.

**Secrets.** Environment only. `.env.example` documents the keys; `.env` is ignored. No
credential, token or key in source, ever — v0 committed an Oracle password and a secret
key, and that is the mistake this rule exists to prevent.

**Dependencies.** Minimum set, unpinned upper bounds in `requirements.txt`. If a dependency
does not earn its place, it does not go in.

---

## Content

**One claim, one source, one date.** No claim publishes without a `source_id` resolving to
a registry entry that is not a placeholder and not superseded. Enforced by
`scripts/validate_content.py` in CI.

**Cite the statement, not the document.** "ICMR STG for Diabetes, §4.2" — not "ICMR STG".
A page range for a whole condition tells a reviewer nothing.

**Where the source is silent, delete the claim.** An empty field is honest. A guessed one
is not. The UI says "not covered" rather than filling the gap.

**No dose, ever.** No strength, frequency or duration of any medicine, in any form. The
validator rejects dose-like text — `500 mg`, `twice daily`, `BD` — in patient-facing
content. Naming a drug class and adding "as prescribed" is the correct pattern.

**Write for a person, not a clinician.** Short sentences, one idea each, no jargon where a
plain word exists. If a term is unavoidable, the glossary defines it and the UI explains it
on first use.

**Rewrite imported text.** v0's content is semicolon-joined lists. It is a starting point,
not prose. Carrying it forward unchanged is how v0's shallowness gets rebuilt.

**Status tags.** Every content file carries `status: draft | in_review | published`.
`published` requires a reviewer, a date, and every claim on a verified source.

---

## Clinical safety

**Escalate, do not diagnose.** The output is a triage tier and a list of conditions to
discuss with a clinician. There is no diagnosis anywhere, and the response model cannot
express one.

**Red flags run first and run alone.** If a rule fires, the user sees the escalation and
nothing else — no candidate conditions, no self-care content. A system that tells someone
with chest pain about their diet is worse than useless.

**Rules are data, with a protocol.** Red-flag thresholds live in content YAML with a
`protocol_ref` each. Changing one is a content review with a citation, not a code change.
No threshold is invented; every rule derives from a published protocol.

**Special populations route out.** Under-18, pregnancy, known renal or hepatic impairment
get a clinician message, not a triage result.

**Regulatory posture.** In India, software claiming to diagnose or treat is a medical
device under CDSCO's medical device software guidance. v1 claims neither. The boundary is
drawn by what the product *claims* and how it *behaves*, not by what the disclaimer says —
so the claim stays narrow and the behaviour stays consistent with it. Any public
description of this work stays inside that line.

**Data.** DPDP Act 2023 applies to health data. No identity stored next to symptoms:
anonymous sessions, a hashed input record for quality monitoring, no account required.

---

## Interface

**Accessible by default.** Keyboard reachable, visible focus, semantic headings, contrast
meeting WCAG AA against the dark tokens, `prefers-reduced-motion` respected.

**Bilingual.** English and ಕನ್ನಡ ship together. A language toggle is not a later feature.

**The limitation notice is permanent.** Not a dismissible banner. It sits on every result
page, every time.

---

## Honesty

**No claim outruns the evidence.** "Educational tool, not clinically validated" is not
boilerplate — it is the accurate description, and it stays until there is validation to
point at.

**Attribution is proportional.** v1 carries no code or content from v0. The debt is the
content taxonomy, and the README says so in three lines. Nothing more is owed and nothing
less is honest.

**Numbers are measured or absent.** A metric in the README has a method behind it. If it
has not been measured, it is not written down.
