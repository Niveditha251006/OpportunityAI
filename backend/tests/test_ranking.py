
from app.matching.ranking import calculate_match_score, rank_matches


def test_score_combines_academic_semantic_and_interest_match():
    result = {
        "eligible": True,
        "academic_relevance": 0.8,
        "semantic_similarity": 0.75,
        "interest_match": 0.50,
    }

    assert calculate_match_score(result) == 72.5


def test_ineligible_opportunity_gets_zero_score():
    result = {
        "eligible": False,
        "academic_relevance": 1.0,
        "semantic_similarity": 0.95,
        "interest_match": 1.0,
    }

    assert calculate_match_score(result) == 0.0


def test_missing_academic_relevance_uses_neutral_default():
    result = {
        "eligible": True,
        "semantic_similarity": 0.75,
        "interest_match": 0.50,
    }

    assert calculate_match_score(result) == 57.5


def test_missing_interest_match_defaults_to_zero():
    result = {
        "eligible": True,
        "academic_relevance": 0.8,
        "semantic_similarity": 0.75,
    }

    assert calculate_match_score(result) == 62.5


def test_scores_are_clamped_to_valid_range():
    result = {
        "eligible": True,
        "academic_relevance": 1.5,
        "semantic_similarity": 1.5,
        "interest_match": -1.0,
    }

    assert calculate_match_score(result) == 80.0


def test_rank_matches_sorts_highest_score_first():
    results = [
        {
            "id": 1,
            "eligible": True,
            "academic_relevance": 0.6,
            "semantic_similarity": 0.40,
            "interest_match": 0.0,
        },
        {
            "id": 2,
            "eligible": True,
            "academic_relevance": 0.9,
            "semantic_similarity": 0.85,
            "interest_match": 1.0,
        },
        {
            "id": 3,
            "eligible": False,
            "academic_relevance": 1.0,
            "semantic_similarity": 0.99,
            "interest_match": 1.0,
        },
    ]

    ranked = rank_matches(results)

    assert [item["id"] for item in ranked] == [2, 1, 3]
    assert [item["match_score"] for item in ranked] == [
        90.5, 42.0, 0.0
    ]
