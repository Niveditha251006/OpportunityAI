def normalize(value):
    return str(value or "").strip().casefold()


FIELD_ALIASES = {
    "computer science": {
        "computer science",
        "cse",
        "computer science and engineering",
    },
    "information technology": {
        "information technology",
        "it",
        "information technology engineering",
    },
    "software engineering": {
        "software engineering",
        "software development",
    },
    "electronics": {
        "electronics",
        "electronics and communication engineering",
        "ece",
    },
}


def field_is_compatible(student_field, opportunity_fields):
    student_field = normalize(student_field)
    opportunity_fields = normalize(opportunity_fields)

    if not opportunity_fields or opportunity_fields == "all":
        return True

    if not student_field:
        return None

    allowed_fields = {
        item.strip().casefold()
        for item in opportunity_fields.split(",")
        if item.strip()
    }

    student_aliases = {student_field}

    for aliases in FIELD_ALIASES.values():
        if student_field in aliases:
            student_aliases.update(aliases)

    return bool(allowed_fields.intersection(student_aliases))


def calculate_academic_relevance(student, opportunity):
    education_level = normalize(student.education_level)
    required_education = normalize(opportunity.education_level)

    if not required_education:
        education_score = 1.0
    elif not education_level:
        education_score = 0.5
    else:
        education_score = float(
            education_level == required_education
        )

    field_compatibility = field_is_compatible(
        student.field,
        opportunity.fields,
    )

    if field_compatibility is None:
        field_score = 0.5
    else:
        field_score = float(field_compatibility)

    return round(
        (education_score + field_score) / 2,
        4,
    )