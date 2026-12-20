"""Response assembly.

Two boundaries live here and nowhere else:

1. A red flag suppresses candidates entirely. Someone reporting chest pain is
   told to seek emergency care, not given diet advice.
2. Special populations are referred, never triaged.
"""

from __future__ import annotations

from sqlalchemy.orm import Session

from app.schemas import AgeBand, Duration, TriageResponse, TriageTier
from app.services import retrieval, triage

LIMITATION_NOTICE = (
    "This is an educational tool, not a diagnosis and not medical advice. "
    "It does not prescribe or give doses, and it has not been clinically validated. "
    "Always speak to a qualified healthcare professional about your symptoms."
)

REFERRAL_MESSAGE = (
    "This tool is not designed for this age group. Please speak to a paediatric "
    "professional or visit your nearest health facility."
)


def build_response(db: Session, symptoms: list[str], age_band: AgeBand, duration: Duration) -> TriageResponse:
    if age_band in triage.REFERRAL_BANDS:
        return TriageResponse(
            tier=TriageTier.urgent,
            tier_message=REFERRAL_MESSAGE,
            fired_flags=[],
            candidates=[],
            limitation_notice=LIMITATION_NOTICE,
        )

    tier, fired = triage.evaluate(db, symptoms, age_band, duration)

    # A fired flag stops the pipeline. No candidates are shown alongside it.
    if fired:
        return TriageResponse(
            tier=tier,
            tier_message=triage.TIER_MESSAGES[tier],
            fired_flags=fired,
            candidates=[],
            limitation_notice=LIMITATION_NOTICE,
        )

    return TriageResponse(
        tier=tier,
        tier_message=triage.TIER_MESSAGES[tier],
        fired_flags=[],
        candidates=retrieval.rank(db, symptoms),
        limitation_notice=LIMITATION_NOTICE,
    )
