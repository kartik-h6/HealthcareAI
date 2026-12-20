from app.schemas import AgeBand, Duration, TriageResponse
from app.services.content import REFERRAL_MESSAGE, build_response


def test_child_is_referred_not_triaged(db):
    result = build_response(db, ["symptom alpha"], AgeBand.child, Duration.days)

    assert result.tier_message == REFERRAL_MESSAGE
    assert result.candidates == []
    assert result.fired_flags == []


def test_child_referral_survives_a_red_flag(db):
    result = build_response(db, ["symptom red"], AgeBand.child, Duration.today)

    assert result.candidates == []
    assert result.tier_message == REFERRAL_MESSAGE


def test_response_model_cannot_express_a_diagnosis():
    """The boundary is structural, not editorial."""
    fields = set(TriageResponse.model_fields)

    assert "diagnosis" not in fields
    assert "predicted_disease" not in fields
    assert "confidence" not in fields
    assert "dose" not in fields
    assert {"tier", "candidates", "limitation_notice"} <= fields


def test_every_response_carries_the_limitation_notice(db):
    for band in (AgeBand.adult, AgeBand.older_adult, AgeBand.child):
        result = build_response(db, ["symptom alpha"], band, Duration.days)
        assert "not a diagnosis" in result.limitation_notice.lower()
