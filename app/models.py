"""The content model.

Design rule enforced throughout: every published clinical statement carries a
source_id. scripts/validate_content.py fails the build when one does not.
"""

from __future__ import annotations

from datetime import date

from sqlalchemy import (
    Boolean,
    Date,
    Float,
    ForeignKey,
    Integer,
    String,
    Text,
    UniqueConstraint,
)
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, relationship


class Base(DeclarativeBase):
    pass


class Source(Base):
    """The evidence registry. One row per citable reference."""

    __tablename__ = "source"

    id: Mapped[str] = mapped_column(String(64), primary_key=True)
    title: Mapped[str] = mapped_column(String(300))
    publisher: Mapped[str] = mapped_column(String(200))
    edition: Mapped[str | None] = mapped_column(String(80), nullable=True)
    year: Mapped[int | None] = mapped_column(Integer, nullable=True)
    url: Mapped[str | None] = mapped_column(String(500), nullable=True)
    accessed_on: Mapped[date | None] = mapped_column(Date, nullable=True)
    superseded: Mapped[bool] = mapped_column(Boolean, default=False)
    placeholder: Mapped[bool] = mapped_column(Boolean, default=False)


class Condition(Base):
    __tablename__ = "condition"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    slug: Mapped[str] = mapped_column(String(120), unique=True)
    name: Mapped[str] = mapped_column(String(200))
    icd10: Mapped[str | None] = mapped_column(String(20), nullable=True)
    body_system: Mapped[str] = mapped_column(String(80))
    # draft | in_review | published
    status: Mapped[str] = mapped_column(String(20), default="draft")
    last_reviewed_on: Mapped[date | None] = mapped_column(Date, nullable=True)

    symptoms: Mapped[list[ConditionSymptom]] = relationship(back_populates="condition")
    content: Mapped[list[ContentBlock]] = relationship(back_populates="condition")


class Symptom(Base):
    """Controlled symptom vocabulary. Free text never reaches this table."""

    __tablename__ = "symptom"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    term: Mapped[str] = mapped_column(String(120), unique=True)
    plain_language_label: Mapped[str] = mapped_column(String(200))
    is_red_flag_capable: Mapped[bool] = mapped_column(Boolean, default=False)


class ConditionSymptom(Base):
    __tablename__ = "condition_symptom"
    __table_args__ = (UniqueConstraint("condition_id", "symptom_id", name="uq_condition_symptom"),)

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    condition_id: Mapped[int] = mapped_column(ForeignKey("condition.id"))
    symptom_id: Mapped[int] = mapped_column(ForeignKey("symptom.id"))
    weight: Mapped[float] = mapped_column(Float, default=0.5)
    source_id: Mapped[str] = mapped_column(ForeignKey("source.id"))

    condition: Mapped[Condition] = relationship(back_populates="symptoms")
    symptom: Mapped[Symptom] = relationship()
    source: Mapped[Source] = relationship()


class RedFlag(Base):
    """One escalation rule. Rules are data, never hardcoded in the engine."""

    __tablename__ = "red_flag"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    symptom_id: Mapped[int] = mapped_column(ForeignKey("symptom.id"))
    age_band: Mapped[str] = mapped_column(String(20), default="any")
    min_duration_days: Mapped[int] = mapped_column(Integer, default=0)
    tier: Mapped[str] = mapped_column(String(20), default="emergency")
    protocol_ref: Mapped[str] = mapped_column(String(120))
    source_id: Mapped[str] = mapped_column(ForeignKey("source.id"))

    symptom: Mapped[Symptom] = relationship()
    source: Mapped[Source] = relationship()


class ContentBlock(Base):
    __tablename__ = "content_block"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    condition_id: Mapped[int] = mapped_column(ForeignKey("condition.id"))
    # diet | activity | tests | specialist | appointment_prep | prevention
    kind: Mapped[str] = mapped_column(String(40))
    body_md: Mapped[str] = mapped_column(Text)
    source_id: Mapped[str] = mapped_column(ForeignKey("source.id"))
    review_status: Mapped[str] = mapped_column(String(20), default="draft")

    condition: Mapped[Condition] = relationship(back_populates="content")
    source: Mapped[Source] = relationship()


class ReviewEvent(Base):
    """Who verified what, against which source, on what date."""

    __tablename__ = "review_event"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    target_table: Mapped[str] = mapped_column(String(60))
    target_id: Mapped[int] = mapped_column(Integer)
    reviewer_role: Mapped[str] = mapped_column(String(80))
    decision: Mapped[str] = mapped_column(String(20))
    note: Mapped[str | None] = mapped_column(Text, nullable=True)
    on: Mapped[date | None] = mapped_column(Date, nullable=True)


class IntakeSession(Base):
    """Anonymous intake record. No name, no contact, no identity."""

    __tablename__ = "intake_session"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    created_on: Mapped[date | None] = mapped_column(Date, nullable=True)
    inputs_hash: Mapped[str] = mapped_column(String(64))
