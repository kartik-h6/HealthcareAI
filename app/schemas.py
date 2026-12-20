"""Request and response contracts.

The constraint that matters is structural: TriageResponse has no field capable
of holding a diagnosis. There is no way for a handler to return one, by
construction rather than by editorial discipline.
"""

from __future__ import annotations

from enum import StrEnum

from pydantic import BaseModel, Field


class AgeBand(StrEnum):
    adult = "adult"
    child = "child"          # under 18 — routed out, never triaged
    older_adult = "older_adult"


class Duration(StrEnum):
    today = "today"
    days = "days"
    weeks = "weeks"
    months = "months"


class TriageTier(StrEnum):
    emergency = "emergency"
    urgent = "urgent"
    routine = "routine"
    self_care = "self_care"


class IntakeRequest(BaseModel):
    symptoms: list[str] = Field(min_length=1, max_length=12)
    age_band: AgeBand = AgeBand.adult
    duration: Duration = Duration.days


class Citation(BaseModel):
    source_id: str
    title: str
    publisher: str
    edition: str | None = None
    year: int | None = None


class ContentBlockOut(BaseModel):
    kind: str
    body_md: str
    citation: Citation
    review_status: str


class Candidate(BaseModel):
    """A condition worth discussing with a clinician. Not a diagnosis."""

    slug: str
    name: str
    matched_symptoms: list[str]
    unmatched_symptoms: list[str]
    score: float
    content: list[ContentBlockOut]


class FiredFlag(BaseModel):
    symptom: str
    tier: TriageTier
    protocol_ref: str
    citation: Citation


class TriageResponse(BaseModel):
    tier: TriageTier
    tier_message: str
    fired_flags: list[FiredFlag] = []
    # Empty whenever a red flag fires. Escalation and candidates never co-occur.
    candidates: list[Candidate] = []
    limitation_notice: str


class ConditionSummary(BaseModel):
    slug: str
    name: str
    body_system: str
    status: str
    content_blocks: int
