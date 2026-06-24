def parse_candidate(candidate):
    profile = candidate["profile"]
    signals = candidate["redrob_signals"]
    skills = candidate["skills"]

    parsed = {
        "candidate_id":
            candidate["candidate_id"],

        "headline":
            profile.get("headline", ""),

        "summary":
            profile.get("summary", ""),

        "years_of_experience":
            profile.get("years_of_experience", 0),

        "current_title":
            profile.get("current_title", ""),

        "current_company":
            profile.get("current_company", ""),

        "current_industry":
            profile.get("current_industry", ""),

        "skills":
            [s["name"] for s in skills],

        "skill_count":
            len(skills),

        "open_to_work":
            signals.get(
                "open_to_work_flag", False
            ),

        "github_score":
            signals.get(
                "github_activity_score", 0
            ),

        "profile_score":
            signals.get(
                "profile_completeness_score", 0
            ),

        "response_rate":
            signals.get(
                "recruiter_response_rate", 0
            ),

        "connection_count":
            signals.get(
                "connection_count", 0
            ),

        "interview_completion_rate":
            signals.get(
                "interview_completion_rate", 0
            )
    }

    return parsed