def build_candidate_document(candidate):
    profile = candidate["profile"]

    headline = profile.get(
        "headline",
        ""
    )

    summary = profile.get(
        "summary",
        ""
    )

    title = profile.get(
        "current_title",
        ""
    )

    years = str(
        profile.get(
            "years_of_experience",
            0
        )
    )

    skills = " ".join(
        skill["name"]
        for skill in candidate["skills"]
    )

    career = " ".join(
        job.get(
            "description",
            ""
        )
        for job in candidate[
            "career_history"
        ]
    )

    previous_titles = " ".join(
        job.get(
            "title",
            ""
        )
        for job in candidate[
            "career_history"
        ]
    )

    certifications = " ".join(
        cert.get(
            "name",
            ""
        )
        for cert in candidate[
            "certifications"
        ]
    )

    document = f"""
    Current Title:
    {title}

    Previous Titles:
    {previous_titles}

    Experience:
    {years} years

    Headline:
    {headline}

    Summary:
    {summary}

    Skills:
    {skills}

    Career History:
    {career}

    Certifications:
    {certifications}
    """

    return document