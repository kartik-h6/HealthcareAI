# Contributing

An internal educational project for the Department of Pharmacy Practice. Contributions are
welcome from anyone in the department — students, faculty, or a clinician willing to review
content. Read `docs/07-system-lock.md` first: it says what is frozen and what is open.

---

## Two kinds of contribution

### Code

1. Open an issue describing the change.
2. Branch as `feat/short-description` or `fix/short-description`.
3. Keep the pull request small and single-purpose.
4. Verify before opening it:
   ```bash
   ruff check .
   python scripts/validate_content.py
   pytest -q
   ```
   All three run in CI. A red build is a stop, not a warning.
5. Say in the pull request what changed, why, and how you verified it.

New behaviour gets a test. The two that must never regress: a fired red flag suppresses
candidate conditions, and `TriageResponse` has no field able to hold a diagnosis.

### Content

Content is the point of this project, and the bar is higher than for code.

1. Copy `content/conditions/_example.yml` to `<slug>.yml`.
2. Add every reference to `content/sources.yml` **first** — `id`, `title`, `publisher`,
   `edition`, `year`, `accessed_on`. Edition and year are not optional; guidance changes.
3. One claim, one source, one date. Cite the statement, not the document.
4. Where the reference is silent, delete the claim. The UI says "not covered". An empty
   field is honest; a guessed one is not.
5. Write for a person, not a clinician. Short sentences, one idea each.
6. Run the gate. Verified coverage should rise. It must never rise by pointing more claims
   at the placeholder.
7. A condition reaches `status: published` only after a reviewer signs it off, with the date
   in `last_reviewed_on`.

The evidence hierarchy and the full procedure: `docs/03-references.md`.

---

## Clinical feature change control

The intended use of this system is fixed in
`docs/adr/ADR-0001-clinical-scope-and-diagnostic-boundary.md`. A pull request **must not**
add:

- any diagnostic, disease-classification or predictive output;
- any dose, strength, frequency or duration of any medicine, including in examples, tests,
  seed data or documentation;
- any output path for under-18s, pregnancy, or known renal or hepatic impairment;
- any free-text clinical input;
- any claim, in code, comment, doc or commit message, that the system is clinically
  validated, approved, or a medical device;
- any red-flag rule without a `protocol_ref` naming the protocol it derives from.

A pull request that does any of these is closed, however good the intention. Open an issue
instead and the intended use gets discussed first.

---

## Review expectations

Every pull request is verified by execution before merge — the code is run, not just the
diff read. Expect comments asking for verification steps. That is the quality bar, not a
judgement of your work.

Content contributions are reviewed twice: once for sourcing, once for plain language.

---

## What not to send

- Automated scanner output without a confirmed finding.
- Rewritten copies of v0's content without sources attached.
- New dependencies that do not earn their place.
- Reformatting-only changes mixed into a functional one.
