from types import SimpleNamespace

from app.matching.academic_relevance import (
    calculate_academic_relevance,
    field_is_compatible,
)


def test_matching_education_and_field():
    student = SimpleNamespace(
        education_level="undergraduate",
        field="Computer Science",
    )
    opportunity = SimpleNamespace(
        education_level="undergraduate",
        fields="Computer Science, Engineering",
    )

    assert calculate_academic_relevance(
        student, opportunity
    ) == 1.0


def test_mismatched_education():
    student = SimpleNamespace(
        education_level="postgraduate",
        field="Computer Science",
    )
    opportunity = SimpleNamespace(
        education_level="undergraduate",
        fields="Computer Science",
    )

    assert calculate_academic_relevance(
        student, opportunity
    ) == 0.5


def test_all_fields_are_compatible():
    assert field_is_compatible(
        "Computer Science", "all"
    ) is True


def test_missing_field_is_unknown():
    assert field_is_compatible(
        None, "Computer Science"
    ) is None


def test_unrelated_field_is_incompatible():
    assert field_is_compatible(
        "Mechanical Engineering", "Computer Science"
    ) is False


def test_missing_academic_information_is_neutral():
    student = SimpleNamespace(
        education_level=None,
        field=None,
    )
    opportunity = SimpleNamespace(
        education_level="undergraduate",
        fields="Computer Science",
    )

    assert calculate_academic_relevance(
        student, opportunity
    ) == 0.5