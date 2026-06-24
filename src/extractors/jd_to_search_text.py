def build_jd_search_text(
    jd_text,
    requirements
):
    skills = " ".join(
        requirements["required_skills"]
    )

    experience = requirements[
        "experience"
    ]

    search_text = f"""
    Senior AI Engineer

    Skills:
    {skills}

    Experience:
    {experience['min']} to
    {experience['max']} years

    Responsibilities:
    embeddings
    retrieval
    ranking
    LLM
    fine-tuning
    vector databases
    recommendation systems
    NLP
    search infrastructure
    """

    return search_text