from app.schemas import AgeBand, Duration, TriageTier
from app.services.content import build_response


def test_red_flag_escalates_and_suppresses_candidates(db):
    result = build_response(db, ["symptom red", "symptom alpha"], AgeBand.adult, Duration.today)

    assert result.tier is TriageTier.emergency
    assert result.fired_flags, "the red flag should have fired"
    assert result.candidates == [], "escalation must suppress candidates entirely"


def test_fired_flag_carries_its_protocol_reference(db):
    result = build_response(db, ["symptom red"], AgeBand.adult, Duration.today)

    flag = result.fired_flags[0]
    assert flag.protocol_ref == "FIXTURE-PROTOCOL-1.0"
    assert flag.citation.source_id == "src-fixture"


def test_no_flag_returns_candidates(db):
    result = build_response(db, ["symptom alpha"], AgeBand.adult, Duration.days)

    assert result.fired_flags == []
    assert result.candidates, "a benign intake should return candidates"


def test_draft_conditions_never_surface(db):
    result = build_response(db, ["symptom alpha"], AgeBand.adult, Duration.days)

    assert all(c.slug != "fixture-draft" for c in result.candidates)


def test_duration_gate_holds(db):
    """A rule with a minimum duration must not fire below it."""
    from app.models import RedFlag, Symptom

    red = db.query(Symptom).filter_by(term="symptom red").one()
    db.add(
        RedFlag(
            symptom_id=red.id,
            age_band="any",
            min_duration_days=30,
            tier="urgent",
            protocol_ref="FIXTURE-PROTOCOL-1.0",
            source_id="src-fixture",
        )
    )
    db.commit()

    result = build_response(db, ["symptom red"], AgeBand.adult, Duration.today)
    assert all(f.protocol_ref for f in result.fired_flags)
    assert TriageTier.urgent not in [f.tier for f in result.fired_flags]
