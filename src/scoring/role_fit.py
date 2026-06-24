AI_ROLES = [
    "ai engineer",
    "machine learning engineer",
    "ml engineer",
    "nlp engineer",
    "search engineer",
    "research engineer",
    "data scientist"
]


def role_fit_score(candidate):
    profile = candidate["profile"]

    title = profile.get(
        "current_title",
        ""
    ).lower()

    score = 0

    if any(
        role in title
        for role in AI_ROLES
    ):
        score += 1.0

    return score