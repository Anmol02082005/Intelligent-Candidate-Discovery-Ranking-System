def behavior_score(candidate):
    signals = candidate["redrob_signals"]

    score = 0

    if signals.get("open_to_work_flag"):
        score += 0.30

    score += (
        signals.get(
            "recruiter_response_rate",
            0
        ) * 0.30
    )

    score += (
        signals.get(
            "interview_completion_rate",
            0
        ) * 0.20
    )

    score += (
        signals.get(
            "offer_acceptance_rate",
            0
        ) * 0.20
    )

    return score