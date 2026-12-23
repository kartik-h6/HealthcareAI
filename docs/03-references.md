# 03 — References

The evidence shelf. In `Knowledge_OS` this is a running list a piece of writing needs
before it can publish. Here it is a file, a table, and a build check.

---

## How a claim gets a source

1. Open the reference. Read the specific statement, not the summary.
2. Add it to `content/sources.yml` with: `id`, `title`, `publisher`, `edition`, `year`,
   `url`, `accessed_on`. Edition and year are not optional — guidance changes and a
   reviewer may check.
3. Repoint the claim at that id.
4. Remove the claim's dependence on `src-v0-unsourced`. If that was its only source, it is
   not yet publishable.
5. Run `python scripts/validate_content.py`. Verified coverage should rise. It must never
   rise by pointing more claims at a placeholder.

## The evidence hierarchy

For an Indian pharmacy-practice context, in order of preference:

| Tier | Source family | Use for |
|---|---|---|
| 1 | **ICMR Standard Treatment Guidelines** | The therapeutic frame: what is usually done for this condition in Indian practice |
| 2 | **National programme guidance** — NPCDCS, NTEP, NVBDCP and equivalents | Condition-specific pathways, screening intervals, referral thresholds |
| 3 | **WHO guidance and patient-education material** | Prevention, self-care, and plain-language explanation |
| 4 | **NLEM** (National List of Essential Medicines) | Whether a medicine belongs in a first-line answer at all |
| 5 | **BNF / Indian Pharmacopoeia** | Anything pharmacological — class, cautions, interactions |
| 6 | Peer-reviewed review articles | Background and prevalence, never for a patient-facing instruction |

Where tiers conflict, the higher tier wins for an Indian deployment, and the conflict is
worth a line in `DECISIONS.md` — a documented disagreement is more useful than a silent
choice.

Record the edition and year of the copy actually consulted. Do not cite a document from
memory or from a search-result snippet.

## What must be cited

- Every `content_block` body — diet, activity, medicine, tests, specialist, severity,
  prevention.
- Every `condition_symptom` weight.
- Every `red_flag` rule, via both `source_id` and `protocol_ref`.

## What cannot be cited, and therefore cannot ship

- Any statement where no reference was found. Delete it; do not soften it.
- Any dose, strength, frequency or duration.
- Any diagnostic criterion presented as a diagnosis.

## The placeholder

`src-v0-unsourced` marks content imported from v0, which recorded no references at all. It
is a marker that a source is *missing*, not a source. The validator refuses to publish a
claim resting on it, which is why coverage currently reads 0%.

There are 700 such claims across 100 draft conditions. They are a queue, not a corpus.

## Symptom weights

The imported weights are the frequency of each symptom within that condition in v0's
**generated** training set. That is a property of the generator, not of medicine. They
exist so the retrieval engine has something to rank on during development and they carry
the placeholder source for exactly that reason. A clinically meaningful weight comes from a
symptom-prevalence table in a real reference, and replacing them is a Phase 3 task.

## Reference hygiene

- One source per claim. Two claims may share a source; one claim may not cite two.
- Superseded editions stay in the registry with `superseded: true`, so the history of a
  claim is visible. They cannot back a published claim.
- Every source has an `accessed_on` date, so a reviewer knows how stale it is.

---

## Rejected sources, and why

The counterpart of the evidence shelf: what was considered and set aside, so the decision is
visible rather than assumed.

| Source type | Verdict | Reason |
|---|---|---|
| **v0's sixteen clinical CSVs** | Rejected as evidence | No reference recorded for any statement. Usable as a content queue, never as a citation. Every claim imported from them points at `src-v0-unsourced` |
| **v0's generated training data** | Rejected as evidence | Produced by `ml/dataset_generator.py` at seed 42. Symptom weights derived from it describe the generator. Scaffolding only |
| **AI-generated clinical summaries** | Rejected | A model cannot attach a citation to a sentence it composed. Every clinical statement must trace to a document a person opened and read |
| **Textbook prose paraphrased from memory** | Rejected | Not checkable. If a reference cannot be named with edition and year, the claim does not exist |
| **Web symptom-checker output** (Mayo, WebMD, Healthline and similar) | Rejected | Not primary sources, no stable edition, and several are commercial products whose clinical basis is not published |
| **Wikipedia and general encyclopaedias** | Rejected as a citation | May be used to find a primary source; never cited itself |
| **Package inserts alone** | Not sufficient alone | Useful for cautions and interactions, but they describe a product, not a care pathway. Pair with a treatment guideline |
| **Guidance for other health systems** (NICE, USPSTF) | Deferred, not rejected | High quality, but the referral thresholds and first-line choices differ from Indian practice. Use only where no Indian equivalent exists, and say so in `DECISIONS.md` |

### The test for a new source

1. Can it be named with publisher, edition and year?
2. Does it say the specific thing being claimed, on a page that can be pointed at?
3. Is it appropriate for an Indian deployment, or is the divergence recorded?
4. Would a pharmacy academic accept it without asking for a better one?

Four yeses, or it does not enter the registry.
