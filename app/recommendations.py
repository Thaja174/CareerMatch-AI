
from app.data_loader import load_jobs
from app.ranking import rank_jobs
from app.candidate import CandidateProfile


def recommend_jobs(
    candidate_skills: list[str] | None = None,
    top_k: int | None = None,
    dataset_path=None,
    candidate_profile: CandidateProfile | None = None,
    semantic_weight: float | None = None,
    embedding_model=None
) -> list[dict]:

    if candidate_skills is not None and candidate_profile is not None:
        raise ValueError(
            "Provide candidate_skills or candidate_profile, not both"
        )

    jobs = (
        load_jobs(dataset_path)
        if dataset_path is not None
        else load_jobs()
    )

    recommendations = rank_jobs(
        candidate_skills=candidate_skills,
        jobs=jobs,
        top_k=top_k,
        candidate_profile=candidate_profile,
        semantic_weight=semantic_weight,
        embedding_model=embedding_model
    )

    return recommendations
