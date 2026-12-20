"""Candidate condition ranking by weighted symptom overlap.

Deliberately not a classifier. A classifier trained on generated data reports an
accuracy that means nothing; a transparent overlap score can be explained to a
clinician line by line, which is worth more than a number nobody trusts.

The score is the harmonic mean of two quantities a clinician would ask about
separately:

  condition_coverage — how much of the condition's own symptom picture the
                       user's input accounts for
  input_coverage     — how much of the user's input this condition explains

Scoring on condition coverage alone rewards a condition with one symptom, which
matches everything and explains nothing. Scoring on input coverage alone rewards
an over-broad condition. The harmonic mean punishes both, and a symptom the
vocabulary does not recognise still dilutes the score instead of vanishing.
"""

from __future__ import annotations

from sqlalchemy import select
from sqlalchemy.orm import Session, selectinload

from app.models import Condition, ConditionSymptom, Symptom
from app.schemas import Candidate, Citation, ContentBlockOut

MAX_CANDIDATES = 3
# An unrecognised symptom still weighs something, so it dilutes a match.
DEFAULT_UNKNOWN_WEIGHT = 0.5


def _citation(source) -> Citation:
    return Citation(
        source_id=source.id,
        title=source.title,
        publisher=source.publisher,
        edition=source.edition,
        year=source.year,
    )


def rank(db: Session, symptoms: list[str], limit: int = MAX_CANDIDATES) -> list[Candidate]:
    wanted = list(dict.fromkeys(symptoms))  # de-duplicate, keep order
    if not wanted:
        return []

    vocabulary = set(db.execute(select(Symptom.term)).scalars().all())
    input_total = sum(1.0 if term in vocabulary else DEFAULT_UNKNOWN_WEIGHT for term in wanted)
    wanted_set = set(wanted)

    conditions = (
        db.execute(
            select(Condition)
            .where(Condition.status == "published")
            .options(
                selectinload(Condition.symptoms).selectinload(ConditionSymptom.symptom),
                selectinload(Condition.content),
            )
        )
        .scalars()
        .all()
    )

    scored: list[tuple[float, Condition, list[str], list[str]]] = []
    for condition in conditions:
        matched = [cs.symptom.term for cs in condition.symptoms if cs.symptom.term in wanted_set]
        if not matched:
            continue

        total_weight = sum(cs.weight for cs in condition.symptoms) or 1.0
        matched_weight = sum(
            cs.weight for cs in condition.symptoms if cs.symptom.term in wanted_set
        )

        condition_coverage = matched_weight / total_weight
        input_coverage = min(len(matched) / input_total, 1.0) if input_total else 0.0

        denominator = condition_coverage + input_coverage
        score = (
            0.0
            if denominator == 0
            else 2 * condition_coverage * input_coverage / denominator
        )

        unmatched = [
            cs.symptom.term for cs in condition.symptoms if cs.symptom.term not in wanted_set
        ]
        scored.append((score, condition, matched, unmatched))

    scored.sort(key=lambda row: row[0], reverse=True)

    out: list[Candidate] = []
    for score, condition, matched, unmatched in scored[:limit]:
        out.append(
            Candidate(
                slug=condition.slug,
                name=condition.name,
                matched_symptoms=matched,
                unmatched_symptoms=unmatched,
                score=round(score, 3),
                content=[
                    ContentBlockOut(
                        kind=block.kind,
                        body_md=block.body_md,
                        citation=_citation(block.source),
                        review_status=block.review_status,
                    )
                    for block in condition.content
                ],
            )
        )
    return out
