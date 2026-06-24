AI_TITLES = [
    "ai engineer",
    "machine learning",
    "ml engineer",
    "data scientist",
    "nlp engineer",
    "research engineer",
    "search engineer",
    "backend engineer",
    "data engineer"
]

AI_KEYWORDS = [
    "retrieval",
    "ranking",
    "recommendation",
    "embedding",
    "embeddings",
    "llm",
    "nlp",
    "machine learning",
    "search",
    "fine-tuning"
]


def calculate_final_score(
    semantic_score,
    candidate,
    requirements
):
    score = semantic_score

    profile = candidate["profile"]
    signals = candidate["redrob_signals"]

    title = profile.get(
        "current_title",
        ""
    ).lower()

    years = profile.get(
        "years_of_experience",
        0
    )

    # Experience
    exp = requirements["experience"]

    if exp:
        minimum = exp["min"]
        maximum = exp["max"]

        if minimum <= years <= maximum:
            score += 0.30
        elif years < minimum:
            score -= 0.20
        else:
            score -= 0.10

    # Open to Work
    if signals.get(
        "open_to_work_flag",
        False
    ):
        score += 0.10

    # Recruiter Response
    score += (
        signals.get(
            "recruiter_response_rate",
            0
        ) * 0.10
    )

    # AI-related titles
    if any(
        word in title
        for word in AI_TITLES
    ):
        score += 0.40

    # Skill Matching
    candidate_skills = {
        skill["name"].lower()
        for skill in candidate["skills"]
    }

    jd_skills = {
        skill.lower()
        for skill in requirements[
            "required_skills"
        ]
    }

    matched_skills = (
        candidate_skills
        .intersection(jd_skills)
    )

    score += (
        len(matched_skills)
        * 0.03
    )

    # Career Understanding
    career_text = " ".join(
        job.get(
            "description",
            ""
        ).lower()
        for job in candidate[
            "career_history"
        ]
    )

    career_matches = sum(
        keyword in career_text
        for keyword in AI_KEYWORDS
    )

    score += (
        career_matches
        * 0.05
    )

    return score