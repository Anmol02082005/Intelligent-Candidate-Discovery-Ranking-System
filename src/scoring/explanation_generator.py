def generate_explanation(
    candidate,
    requirements
):
    reasons = []

    profile = candidate["profile"]

    title = profile.get(
        "current_title",
        "Unknown"
    )

    years = profile.get(
        "years_of_experience",
        0
    )

    reasons.append(
        f"{years} years experience"
    )

    reasons.append(
        f"Current role: {title}"
    )

    skills = [
        s["name"]
        for s in candidate["skills"]
    ]

    matched = []

    for skill in requirements[
        "required_skills"
    ]:
        if skill in skills:
            matched.append(skill)

    if matched:
        reasons.append(
            "Matched skills: "
            + ", ".join(
                matched[:5]
            )
        )

    return " | ".join(
        reasons
    )