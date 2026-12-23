# The v1 content import

`scripts/import_v1_content.py` converted the earlier project's clinical CSVs into the
content model of this repository. This note records what came across, what did not, and
what has to happen before any of it can be shown to anyone.

## What was imported

100 conditions, from 13 CSVs, producing 700 content blocks:

| v1 CSV | → content kind | Notes |
|---|---|---|
| `diet.csv` | `diet` | Recommended and Avoid combined into one block |
| `exercise.csv` | `activity` | Exercise and duration |
| `medicine.csv` | `medicine` | Medicine class and type; no doses present anywhere in the source |
| `doctor_specialist.csv` | `specialist` | |
| `disease_lab_tests.csv` | `tests` | |
| `disease_prevention.csv` | `prevention` | Prevention1–3 joined |
| `disease_severity.csv` | `severity` | |

Symptom profiles were derived from that project's `Training.csv`: for each condition, the
observed frequency of each symptom across its rows, keeping those at 30% or above, capped
at twelve per condition.

## What was not imported, and why

| v1 CSV | Reason |
|---|---|
| `disease_causes.csv` | Clinician-facing reference, no matching patient-navigation kind, unsourced |
| `disease_complications.csv` | Same |
| `disease_diagnosis.csv` | Same, and diagnosis content is out of scope by design |
| `disease_risk_factors.csv` | Same |
| `disease_treatment.csv` | Same |
| `health_tips.csv` | Generic advice, not condition-specific |
| `symptom_description.csv` | A glossary, not condition content |
| `symptom_precaution.csv` | Duplicates `disease_prevention.csv` |
| `emergency_level.csv` | Belongs in the triage rule table, not in content — see below |
| `bmi_recommendation.csv` | Empty file |

`emergency_level.csv` is the interesting omission. It holds an urgency level and a
recommended action per condition, which is exactly the shape the triage engine needs. It
was left out because a red-flag rule requires a `protocol_ref`, and inventing one would
defeat the point of the field. Those rows are the raw material for Phase 2: populate the
rule table from a published triage protocol, cite it, and record where each rule came
from. The file also has unquoted commas in several rows, so only 82 of 100 parse without
repair.

## The placeholder source

`sources.yml` contains exactly one entry, `src-v1-unsourced`, marked `placeholder: true`.
Every imported claim points at it. It is not a source — it is a marker that says the
source is missing.

The validator enforces the distinction:

- A claim with a **placeholder** source cannot be published. The build fails.
- A claim with a **verified** source can.
- Coverage is reported on verified sources only, which is why it reads **0%**.

## From 100 drafts to 25 published conditions

1. **Cull to 25.** Choose by Indian primary-care burden, not by what is easy to write.
   Delete the rest, or move them to `content/archive/` — the validator only reads
   `content/conditions/*.yml`. A hundred half-sourced rows is what v1 was; the point of
   this rebuild is depth.
2. **Open a reference per condition.** ICMR Standard Treatment Guidelines, WHO guidance,
   the relevant national programme (NPCDCS, NTEP, NVBDCP), or BNF / Indian Pharmacopoeia
   for anything pharmacological. Record edition and year.
3. **Add it to `sources.yml`** with a real id, and delete `placeholder: true`.
4. **Repoint each claim** at the real source — one claim, one source, one date. Where the
   reference is silent, delete the claim rather than keeping it on the placeholder.
5. **Rewrite the body.** The imported text is a semicolon-joined list. Patient-facing
   prose is not. This is the slow part and it is the part that makes the content yours.
6. **Set `status: published`** and `last_reviewed_on` only after a reviewer has signed it
   off.
7. **Re-run the validator.** Verified coverage should rise. It should never rise by
   pointing more claims at the placeholder.

## Symptom weights

The weights are the frequency of each symptom within that condition in a **generated**
training set — a property of the generator, not of medicine. They exist so the retrieval
engine has something to rank on during development. Treat them as scaffolding: a
clinically meaningful weight would come from a symptom-prevalence table in a real
reference, and that is a Phase 3 task.
