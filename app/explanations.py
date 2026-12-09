
def explain_recommendation(ranked_job: dict) -> dict:
    """
    Explain the matching evidence for an already-ranked job.

    This function does not modify ranking scores or job eligibility.
    """

    matched_required = ranked_job.get("matched_required_skills", [])
    missing_required = ranked_job.get("missing_required_skills", [])
    matched_preferred = ranked_job.get("matched_preferred_skills", [])
    matched_preferences = ranked_job.get("matched_preferences", [])
    missing_preferences = ranked_job.get("missing_preferences", [])

    reasons = []

    if matched_required:
        reasons.append(
            f"Matches {len(matched_required)} required skills: "
            + ", ".join(matched_required)
        )

    if missing_required:
        reasons.append(
            "Missing required skills: "
            + ", ".join(missing_required)
        )

    if matched_preferred:
        reasons.append(
            "Also matches preferred skills: "
            + ", ".join(matched_preferred)
        )

    if matched_preferences:
        reasons.append(
            "Matches candidate preferences: "
            + ", ".join(matched_preferences)
        )

    if missing_preferences:
        reasons.append(
            "Does not match these preferences: "
            + ", ".join(missing_preferences)
        )

    if not reasons:
        reasons.append(
            "No specific matching strengths or gaps were identified."
        )

    return {
        "job_id": ranked_job.get("job_id"),
        "reasons": reasons,
        "matched_required_skills": matched_required,
        "missing_required_skills": missing_required,
        "matched_preferred_skills": matched_preferred,
        "matched_preferences": matched_preferences,
        "missing_preferences": missing_preferences,
        "match_summary": ranked_job.get("match_summary", ""),
        "score_breakdown": ranked_job.get("score_breakdown", {})
    }