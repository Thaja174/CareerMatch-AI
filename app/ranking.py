
from app.scoring import score_job
from app.candidate import CandidateProfile
from app.preferences import evaluate_preferences


def rank_jobs(
    candidate_skills: list[str] | None,
    jobs: list[dict],
    top_k: int | None = None,
    candidate_profile: CandidateProfile | None = None,
    skill_weight: float = 0.8,
    preference_weight: float = 0.2
) -> list[dict]:

    if skill_weight < 0 or preference_weight < 0:
        raise ValueError("Weights cannot be negative")

    if skill_weight + preference_weight == 0:
        raise ValueError("At least one weight must be positive")

    if candidate_profile is not None:
        candidate_skills = candidate_profile.skills

    if candidate_skills is None:
        candidate_skills = []

    ranked_jobs = []

    for job in jobs:

        skill_result = score_job(
            candidate_skills,
            job["required_skills"],
            job["preferred_skills"]
        )

        preference_result = {
            "eligible": True,
            "preference_score": 0.0,
            "matched_preferences": [],
            "missing_preferences": []
        }

        if candidate_profile is not None:
            preference_result = evaluate_preferences(
                candidate_profile,
                job
            )

        # Apply hard constraints
        if not preference_result["eligible"]:
            continue

        skill_score = skill_result["score"]

        preference_score = preference_result["preference_score"]

        total_weight = skill_weight + preference_weight

        skill_contribution = (
            skill_weight * skill_score
        ) / total_weight

        preference_contribution = (
            preference_weight * preference_score
        ) / total_weight

        final_score = (
            skill_contribution
            + preference_contribution
        )

        matched_required = len(
            skill_result["matched_required_skills"]
        )

        total_required = len(
            job["required_skills"]
        )

        matched_preferred = len(
            skill_result["matched_preferred_skills"]
        )

        total_preferred = len(
            job["preferred_skills"]
        )

        match_summary = (
            f"Matched {matched_required}/{total_required} "
            f"required skills and "
            f"{matched_preferred}/{total_preferred} "
            f"preferred skills."
        )

        ranked_jobs.append({
            **job,
            **skill_result,
            "skill_score": skill_score,
            "preference_score": preference_score,
            "score": round(final_score, 4),
            "score_breakdown": {
            "skill_score": round(skill_score, 4),
            "preference_score": round(preference_score, 4),
            "skill_weight": skill_weight,
            "preference_weight": preference_weight,
            "skill_contribution": round(skill_contribution, 4),
            "preference_contribution": round(preference_contribution, 4),
            "final_score": round(final_score, 4)
            },
            "matched_preferences": preference_result[
                "matched_preferences"
            ],
            "missing_preferences": preference_result[
                "missing_preferences"
            ],
            "match_summary": match_summary
        })

    ranked_jobs.sort(
        key=lambda job: job["score"],
        reverse=True
    )

    if top_k is not None:
        ranked_jobs = ranked_jobs[:top_k]

    return ranked_jobs
