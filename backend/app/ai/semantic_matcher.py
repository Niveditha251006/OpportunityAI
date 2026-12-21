from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


def calculate_similarity(
    student_text: str,
    opportunity_text: str
) -> float:
    student_text = (student_text or "").strip()
    opportunity_text = (opportunity_text or "").strip()

    if not student_text or not opportunity_text:
        return 0.0

    vectorizer = TfidfVectorizer(
        stop_words="english",
        ngram_range=(1, 2)
    )

    try:
        vectors = vectorizer.fit_transform(
            [student_text, opportunity_text]
        )
    except ValueError:
        return 0.0

    similarity = cosine_similarity(
        vectors[0:1],
        vectors[1:2]
    )[0][0]

    return float(similarity)
