"""Red-flag escalation engine.

Rules are rows in the red_flag table, each carrying the protocol reference it
derives from. The engine holds no clinical thresholds of its own — that is the
point. Populating the rule table is a clinical task with a citation attached,
not a coding task.
"""

from __future__ import annotations

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models import RedFlag, Symptom
from app.schemas import AgeBand, Citation, Duration, FiredFlag, TriageTier

DURATION_DAYS = {
    Duration.today: 0,
    Duration.days: 2,
    Duration.weeks: 14,
    Duration.months: 90,
}

# Special populations are routed out before triage, not scored by it.
REFERRAL_BANDS = {AgeBand.child}

TIER_MESSAGES = {
    TriageTier.emergency: (
        "One or more of the symptoms you selected needs emergency care now. "
        "Go to the nearest emergency department or call for an ambulance."
    ),
    TriageTier.urgent: "You should see a doctor today.",
    TriageTier.routine: "Book an appointment with a doctor.",
    TriageTier.self_care: "This can usually be managed at home. Return if it changes.",
}

TIER_ORDER = [TriageTier.emergency, TriageTier.urgent, TriageTier.routine, TriageTier.self_care]


def _citation(source) -> Citation:
    return Citation(
        source_id=source.id,
        title=source.title,
        publisher=source.publisher,
        edition=source.edition,
        year=source.year,
    )


def evaluate(db: Session, symptoms: list[str], age_band: AgeBand, duration: Duration) -> tuple[TriageTier, list[FiredFlag]]:
    """Return the highest tier any matching rule demands, plus the rules that fired."""
    if not symptoms:
        return TriageTier.routine, []

    days = DURATION_DAYS[duration]
    rows = db.execute(
        select(RedFlag, Symptom)
        .join(Symptom, RedFlag.symptom_id == Symptom.id)
        .where(Symptom.term.in_(symptoms))
    ).all()

    fired: list[FiredFlag] = []
    for flag, symptom in rows:
        if flag.age_band not in ("any", age_band.value):
            continue
        if days < flag.min_duration_days:
            continue
        fired.append(
            FiredFlag(
                symptom=symptom.term,
                tier=TriageTier(flag.tier),
                protocol_ref=flag.protocol_ref,
                citation=_citation(flag.source),
            )
        )

    if not fired:
        return TriageTier.routine, []

    fired.sort(key=lambda f: TIER_ORDER.index(f.tier))
    return fired[0].tier, fired
