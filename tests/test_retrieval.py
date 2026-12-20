from app.services import retrieval


def test_ranking_prefers_the_stronger_overlap(db):
    ranked = retrieval.rank(db, ["symptom alpha", "symptom beta"])

    assert [c.slug for c in ranked][0] == "fixture-a"
    assert ranked[0].score > ranked[1].score


def test_matched_and_unmatched_are_reported(db):
    ranked = retrieval.rank(db, ["symptom alpha"])
    top = ranked[0]

    assert "symptom alpha" in top.matched_symptoms
    assert "symptom beta" in top.unmatched_symptoms


def test_candidate_cap_is_respected(db):
    assert len(retrieval.rank(db, ["symptom alpha", "symptom beta"])) <= retrieval.MAX_CANDIDATES


def test_every_candidate_content_block_carries_a_citation(db):
    for candidate in retrieval.rank(db, ["symptom alpha", "symptom beta"]):
        for block in candidate.content:
            assert block.citation.source_id


def test_empty_input_returns_nothing(db):
    assert retrieval.rank(db, []) == []
