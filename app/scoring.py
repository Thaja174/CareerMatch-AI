
from app.matching import match_required_skills


def score_job(
    candidate_skills: list[str],
    required_skills: list[str],
    preferred_skills: list[str]
) -> dict:

    required_result = match_required_skills(
        candidate_skills,
        required_skills
    )

    preferred_result = match_required_skills(
        candidate_skills,
        preferred_skills
    )

    required_coverage = required_result["coverage"]
    preferred_coverage = preferred_result["coverage"]

    if required_skills and preferred_skills:
        score = (
            0.8 * required_coverage
            + 0.2 * preferred_coverage
        )
    elif required_skills:
        score = required_coverage
    elif preferred_skills:
        score = preferred_coverage
    else:
        score = 0.0

    return {
        "required_coverage": required_coverage,
        "preferred_coverage": preferred_coverage,
        "matched_required_skills": required_result["matched_skills"],
        "missing_required_skills": required_result["missing_skills"],
        "matched_preferred_skills": preferred_result["matched_skills"],
        "score": round(score, 4)
    }
