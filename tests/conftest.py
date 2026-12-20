"""Test fixtures: an in-memory database seeded with fixture content.

The fixture content is invented for testing the engine, not for patients.
It is never loaded by scripts/seed.py and never appears in content/.
"""

from __future__ import annotations

import pytest
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

from app.models import Base, Condition, ConditionSymptom, ContentBlock, RedFlag, Source, Symptom


@pytest.fixture()
def db():
    engine = create_engine(
        "sqlite://",
        connect_args={"check_same_thread": False},
        poolclass=StaticPool,
    )
    Base.metadata.create_all(engine)
    Session = sessionmaker(bind=engine, autoflush=False, expire_on_commit=False)
    session = Session()
    try:
        seed(session)
        yield session
    finally:
        session.close()


def _source(db, sid, placeholder=False):
    db.add(
        Source(
            id=sid,
            title=f"Fixture reference {sid}",
            publisher="Test Publisher",
            year=2026,
            placeholder=placeholder,
        )
    )


def sym(db, term, red_flag_capable=False):
    """Symptom terms are unique — reuse rather than re-insert."""
    existing = db.query(Symptom).filter_by(term=term).one_or_none()
    if existing:
        return existing
    row = Symptom(term=term, plain_language_label=term, is_red_flag_capable=red_flag_capable)
    db.add(row)
    db.flush()
    return row


def seed(db):
    _source(db, "src-fixture")
    _source(db, "src-placeholder", placeholder=True)

    # A published condition with sourced content.
    cond = Condition(slug="fixture-a", name="Fixture A", body_system="test", status="published")
    db.add(cond)
    db.flush()

    for term, weight in (("symptom alpha", 0.9), ("symptom beta", 0.4)):
        s = sym(db, term)
        db.add(
            ConditionSymptom(
                condition_id=cond.id, symptom_id=s.id, weight=weight, source_id="src-fixture"
            )
        )

    for kind in ("diet", "specialist"):
        db.add(
            ContentBlock(
                condition_id=cond.id,
                kind=kind,
                body_md=f"Fixture {kind} statement.",
                source_id="src-fixture",
                review_status="published",
            )
        )

    # A second published condition that overlaps less.
    cond2 = Condition(slug="fixture-b", name="Fixture B", body_system="test", status="published")
    db.add(cond2)
    db.flush()
    s2 = sym(db, "symptom beta")
    db.add(
        ConditionSymptom(
            condition_id=cond2.id, symptom_id=s2.id, weight=0.2, source_id="src-fixture"
        )
    )
    db.add(
        ContentBlock(
            condition_id=cond2.id,
            kind="diet",
            body_md="Fixture diet statement for B.",
            source_id="src-fixture",
            review_status="published",
        )
    )

    # A red flag on a distinct symptom.
    red = sym(db, "symptom red", red_flag_capable=True)
    db.add(
        RedFlag(
            symptom_id=red.id,
            age_band="any",
            min_duration_days=0,
            tier="emergency",
            protocol_ref="FIXTURE-PROTOCOL-1.0",
            source_id="src-fixture",
        )
    )

    # A draft condition must never surface in results.
    draft = Condition(slug="fixture-draft", name="Fixture Draft", body_system="test", status="draft")
    db.add(draft)
    db.flush()
    sd = sym(db, "symptom alpha")
    db.add(
        ConditionSymptom(
            condition_id=draft.id, symptom_id=sd.id, weight=1.0, source_id="src-fixture"
        )
    )
    db.commit()
