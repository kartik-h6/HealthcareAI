# 10 — The worked example

One condition, sourced end to end, so the real cost of the other twenty-four is known before
anyone commits to them. This is the procedure the rest will follow, and the record of what it
actually took.

**Condition: Type 2 Diabetes Mellitus.** File: `content/conditions/diabetes-mellitus.yml`.

---

## Why this condition

Chosen against the criteria in `05-plan.md` §6, in this order:

1. **Burden.** Diabetes is among the highest-volume conditions in Indian primary care and is
   covered by a national programme, so guidance exists at the level a pharmacy student will
   actually work at.
2. **A citable reference exists, and is short.** ICMR publishes a one-page Standard Treatment
   Workflow for Type 2 diabetes. A one-page source is the difference between a condition that
   can be sourced in an afternoon and one that takes a week.
3. **Chronic.** The comprehension gap is worst in long-term management, which is where
   patient-education content earns its place.
4. **Red flags are genuinely life-saving.** Hypoglycaemia and ketoacidosis kill. That makes it
   a real test of the triage layer rather than a decorative one.
5. **Useful without dosing.** Diet, activity, investigations, referral pathways and
   prevention advice are all useful with no dose anywhere — so the no-dose rule costs nothing
   here.

---

## What was sourced

Two references, both opened and read:

| id | Reference | Used for |
|---|---|---|
| `icmr-stw-t2dm-2022` | ICMR Standard Treatment Workflow — Diabetes Mellitus Type 2, July 2022 | Symptoms, medicine pathway, investigations, referral pathways |
| `icmr-t2dm-guidelines-2018` | ICMR Guidelines for Management of Type 2 Diabetes, 2018 | First-line management, screening and risk factors |

Six content blocks now rest on these. The gate reports **6 verified blocks, 1% coverage** — up
from 0%, and computed from non-placeholder sources only.

---

## What this changed about the writing

The v0 version of this condition was three times longer and cited nothing. Its diet block
listed eight food categories with confidence. The sourced version says less:

> "Guidance on healthy dietary practice, taken together with regular physical activity, is what
> the national guidance recommends first. Ask for a diet plan that fits the food you actually
> eat and can afford."

That is thinner. It is also defensible — it is what the ICMR document says, and it does not
pretend to be a diet plan. **A specific Indian food list needs a dietary guideline, not a
treatment guideline.** That reference has not been obtained, so the list is absent rather than
invented. This is the trade the whole project is built on, and it is worth seeing once at this
scale.

---

## What is deliberately missing, and why

| Missing | Reason | Next step |
|---|---|---|
| **Red flags** | The escalation rules for diabetes come from the Diabetic Ketoacidosis and hypoglycaemia pathways, which ICMR publishes as separate workflows. Those have not been read | Obtain the DKA STW, read it, and populate `red_flags` with a `protocol_ref` per rule |
| **Severity** | No reference found that states severity plainly. v0's line — "Moderate; may become serious if poorly controlled" — is a judgement with no source | Leave it out until a reference supports it |
| **Specific food lists** | A treatment guideline is not a dietary guideline | Obtain an ICMR or national dietary guideline |
| **Symptom weights** | Still prevalence in v0's generated training set. The *terms* are corroborated by the STW; the *numbers* are not | Replace with weights from a symptom-prevalence table |
| **Appointment preparation** | Nothing sourced yet | Add once a counselling reference is in hand |

---

## The procedure, for the next twenty-four

1. Open the ICMR Standard Treatment Workflow for the condition, if one exists. Read it in full;
   it is one page.
2. Add both it and any supporting guideline to `content/sources.yml` with edition, year and
   the URL you actually opened.
3. Write one block per content kind, saying only what the source says. Where the source is
   silent, omit the block.
4. Keep it dose-free. Numeric glucose and pressure thresholds count as clinical detail, not
   patient copy — write "your doctor will check your fasting sugar", not a number.
5. Leave `status: draft`. Sourced is not reviewed.
6. Run the gate. Verified coverage should rise. If it rose because more claims point at
   `src-v0-unsourced`, nothing happened.

## What it cost

About two hours, most of it reading rather than writing. The writing is the fast part once the
reference is open — which is the finding that matters: **the constraint on 25 conditions is
reading time, not authoring time.** Budget for it accordingly.
