# ADR-0003 — Language ordering

| | |
|---|---|
| **Status** | Accepted |
| **Date** | 2026-12-23 |
| **Decided by** | Kartik H — project author |
| **Supersedes** | The open question in `05-plan.md` §6 and `07-system-lock.md` §5.2 |

## Context

The comprehension gap named in `00-product-requirements.md` is partly a language gap, so the
authoring language looked like a product decision rather than a localisation chore. Three
options were on the table: English first, Kannada first, or both simultaneously from the
first condition.

The deciding fact is who operates the tool. v1's users are M.Pharm (Pharmacy Practice)
students and faculty. They read English. The patient is the **subject** of the content, not
the operator — which was already settled in the PRD.

## Decision

**English is the authoring and working language.** Content is written, reviewed and published
in English. Kannada is deferred to a later phase, not cancelled.

Concretely:

- `content/conditions/*.yml` bodies are authored in English.
- The interface ships in English.
- The bilingual design tokens are already in place — the font stack carries
  `Noto Sans Kannada` — so a Kannada rendering is an addition, not a rebuild.
- Adding a language later means translating reviewed content, never re-authoring it. That is
  the point of deciding this way round.

## Rejected alternatives

**Kannada first.** Rejected on the operator question. It would slow authoring and require a
reviewer fluent in written Kannada for every condition, to serve users who do not need it.

**Simultaneous.** Rejected as roughly double the review cost per condition, for a benefit
that accrues at the point a patient reads the output — which is not a v1 function.

**Both, unreviewed.** Rejected outright. Machine-translated clinical text without a
pharmacist reading it is worse than English text a student understands.

## Consequences

**What this costs.** v1 does not close the language half of the comprehension gap. A student
who wants to hand the output to a Kannada-speaking patient still translates on the spot,
which is exactly the failure mode the project exists to reduce.

**What this buys.** Phase 1 can start. Content review is single-language, so 25 conditions
are achievable in the time available.

**What it commits us to.** The deferred Kannada rendering is a real debt, not a cancelled
feature. It should appear in `05-plan.md` as a Phase 5+ item rather than disappearing.

**The question this raised has been answered (2026-12-23).** The workflow is: the student
reads the output and counsels the patient in the patient's own language, verbally. The output
is not shown to the patient. English-only is therefore adequate for v1 on its own terms, not
merely adequate for now.

The ADR still needs superseding if that workflow changes — if the output is ever put in front
of a patient, the language debt becomes a live defect rather than a deferred option.
