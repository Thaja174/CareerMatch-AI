import math

from app.scoring import score_job
from app.candidate import CandidateProfile
from app.preferences import evaluate_preferences
from app.explanations import explain_recommendation
from app.semantic_matching import build_candidate_text

def rank_jobs(
    candidate_skills: list[str] | None,
    jobs: list[dict],
    top_k: int | None = None,
    candidate_profile: CandidateProfile | None = None,
    skill_weight: float | None = None,
    preference_weight: float | None = None,
    semantic_weight: float | None = None,
    embedding_model=None
) -> list[dict]:



    # Resolve default ranking configuration.
    # Personalized profiles use hybrid ranking by default.
    # Skill-only callers retain the original behavior.

    if (
        skill_weight is None
        and preference_weight is None
        and semantic_weight is None
    ):
        if candidate_profile is not None:
            skill_weight = 0.75
            preference_weight = 0.20
            semantic_weight = 0.05
        else:
            skill_weight = 0.80
            preference_weight = 0.20
            semantic_weight = 0.0

    else:
        if skill_weight is None:
            skill_weight = 0.80

        if preference_weight is None:
            preference_weight = 0.20

        if semantic_weight is None:
            semantic_weight = 0.0

    weights = [
        skill_weight,
        preference_weight,
        semantic_weight
    ]
        
    for weight in weights:
        if isinstance(weight, bool) or not isinstance(weight, (int, float)):
            raise ValueError("Weights must be numeric")

        if not math.isfinite(weight):
            raise ValueError("Weights must be finite")

        if weight < 0:
            raise ValueError("Weights cannot be negative")

    total_weight = sum(weights)

    if total_weight == 0:
        raise ValueError("At least one weight must be positive")

    if top_k is not None:
        if isinstance(top_k, bool) or not isinstance(top_k, int):
            raise ValueError("top_k must be a non-negative integer")

        if top_k < 0:
            raise ValueError("top_k cannot be negative")
        

    if semantic_weight > 0 and candidate_profile is None:
        raise ValueError(
            "Semantic scoring requires a candidate profile"
        )

    if candidate_profile is not None:
        candidate_skills = candidate_profile.skills

    if candidate_skills is None:
        candidate_skills = []

    if semantic_weight > 0 and embedding_model is None:
        from app.embeddings import get_embedding_model

        embedding_model = get_embedding_model()

    candidate_embedding = None

    if semantic_weight > 0 and hasattr(
        embedding_model,
        "encode_texts"
    ):
        candidate_text = build_candidate_text(
            candidate_profile
        )

        candidate_embedding = embedding_model.encode_texts(
            [candidate_text]
        )[0]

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

        # Hard constraints must be satisfied first.
        if not preference_result["eligible"]:
            continue

        skill_score = skill_result["score"]

        preference_score = preference_result["preference_score"]

        semantic_score = 0.0

        if semantic_weight > 0:
            from app.semantic_matching import calculate_semantic_score

            semantic_score = calculate_semantic_score(
                candidate_profile,
                job,
                embedding_model,
                candidate_embedding=candidate_embedding
            )

        skill_contribution = (
            skill_weight * skill_score
        ) / total_weight

        preference_contribution = (
            preference_weight * preference_score
        ) / total_weight

        semantic_contribution = (
            semantic_weight * semantic_score
        ) / total_weight

        final_score = (
            skill_contribution
            + preference_contribution
            + semantic_contribution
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

        ranked_job = {
            **job,
            **skill_result,
            "skill_score": skill_score,
            "preference_score": preference_score,
            "semantic_score": round(semantic_score, 4),
            "score": round(final_score, 4),
            "score_breakdown": {
                "skill_score": round(skill_score, 4),
                "preference_score": round(preference_score, 4),
                "semantic_score": round(semantic_score, 4),
                "skill_weight": skill_weight,
                "preference_weight": preference_weight,
                "semantic_weight": semantic_weight,
                "skill_contribution": round(skill_contribution, 4),
                "preference_contribution": round(preference_contribution, 4),
                "semantic_contribution": round(semantic_contribution, 4),
                "final_score": round(final_score, 4)
            },
            "matched_preferences": preference_result[
                "matched_preferences"
            ],
            "missing_preferences": preference_result[
                "missing_preferences"
            ],
            "match_summary": match_summary
        }

        ranked_job["explanation"] = explain_recommendation(
            ranked_job
        )

        ranked_jobs.append(ranked_job)

    ranked_jobs.sort(
        key=lambda job: job["score"],
        reverse=True
    )

    if top_k is not None:
        ranked_jobs = ranked_jobs[:top_k]

    return ranked_jobs
