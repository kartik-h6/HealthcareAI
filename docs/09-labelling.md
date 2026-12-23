# 09 — Labelling and intended use

The exact wording a user must see, treated as a reviewed artefact rather than a string in a
template. Follows `PMAS/docs/15-labelling-and-intended-use.md`.

---

## Intended use — the fixed statement

> HealthcareAI is an educational tool for pharmacy students and faculty. It takes a short
> symptom list and returns a triage tier — how soon to seek care — together with
> care-navigation information for conditions worth discussing with a clinician. It does not
> diagnose, does not prescribe, and does not give doses. It is not a medical device and has
> not been clinically validated.

This statement is fixed by `adr/ADR-0001-clinical-scope-and-diagnostic-boundary.md`. Changing
it requires a new ADR.

## Claims that must never be made

In code, comments, documentation, commit messages, presentations or conversation:

- that the system diagnoses, predicts, detects or rules out a condition;
- that it is clinically validated, accurate, or safe for patient use;
- that it is a medical device, is CDSCO-approved, or complies with any device standard;
- that it replaces a clinician, a pharmacist, or professional advice;
- any accuracy figure derived from v0's generated dataset.

## Wording the user must always see

**On every result page, permanently, not dismissible:**

> This is an educational tool, not a diagnosis and not medical advice. It does not prescribe
> or give doses, and it has not been clinically validated. Always speak to a qualified
> healthcare professional about your symptoms.

Implemented as `LIMITATION_NOTICE` in `app/services/content.py`.

**When a red flag fires:**

> One or more of the symptoms you selected needs emergency care now. Go to the nearest
> emergency department or call for an ambulance.

No candidate conditions, no self-care content, no further information on the same screen.

**For a special population:**

> This tool is not designed for this age group. Please speak to a paediatric professional or
> visit your nearest health facility.

**On the index page, before any input:**

> This tool does not diagnose, does not prescribe, and does not give doses. It has not been
> clinically validated.

## Wording the user must never see

- "You have …", "This indicates …", "Likely diagnosis …"
- Any percentage presented as the chance of a condition
- Any medicine with a strength, frequency or duration
- "Consult your doctor" as the *only* instruction when a red flag has fired

## Where these strings live

| String | Location |
|---|---|
| Limitation notice | `app/services/content.py` — `LIMITATION_NOTICE` |
| Tier messages | `app/services/triage.py` — `TIER_MESSAGES` |
| Referral message | `app/services/content.py` — `REFERRAL_MESSAGE` |
| Index disclaimer | `app/templates/index.html` |

Changing any of them is a labelling change. It needs review, and the change belongs in the
pull request description so a reviewer sees it rather than discovering it.
