# 08 — AI usage disclosure

How this project is built, stated plainly, because a reviewer is entitled to know and
because pretending otherwise would be its own kind of unsourced claim.

## The honest description

This project is **AI-directed**, not hand-coded. The author is a pharmacist, not a software
engineer. The division of labour is:

| The author decides | AI assistance produces |
|---|---|
| What the product is and what it refuses to do | Application code, written to specification |
| The clinical content model and the safety rules | Tests, documentation drafts, refactors |
| Which sources count as evidence | YAML conversion, boilerplate, CI configuration |
| What "correct" means, and when a result is wrong | — |
| Every merge to `main` | — |

The author owns the architecture, the scope, the clinical decisions, the verification and
the consequences. The code was generated under direction and then read, tested and corrected.
Saying "I wrote every line" would be false; saying "AI built this" would be equally false and
would understate the part that matters, which is the judgement about what to build and what
to refuse.

## Why this is disclosed rather than hidden

`PMAS/docs/11-ai-usage-disclosure.md` sets the precedent, and the reasoning carries over:

- A reviewer assessing a health-adjacent project should know how it was made.
- Disclosure is cheap. Being found out is not.
- In a viva, "I directed this and here is how I verified it" is a stronger answer than a
  claim of authorship that a follow-up question can dismantle.

## What was generated, and what that means for trust

The generated code is not trusted because it was generated. It is trusted because:

- the content gate fails the build on an unsourced or dose-bearing claim;
- 17 tests cover the safety boundaries, and two of them assert the boundaries directly;
- CI runs lint, the gate and the suite on every push;
- every claim in the README has a command behind it.

Where AI assistance was wrong, it was wrong in ways the tests caught — the retrieval score
is the clearest example: the first implementation scored a single-symptom condition at 1.0
and outranked a condition that matched everything. A test found it. The formula was fixed,
not the test.

## What AI did not do

No model generates clinical text at request time, and none is in the request path. There is
no LLM in the product. Every clinical sentence shown to a user is written by a person and
attached to a citation.

## Content

Clinical content is **not** AI-generated for publication. Imported v0 content is unsourced
and marked as such; it cannot publish. New content is written against a named reference and
reviewed. If any AI assistance is used to draft a content block, the source is still opened
and read by a person before the claim is repointed at it — a citation that was not read is
not a citation.
