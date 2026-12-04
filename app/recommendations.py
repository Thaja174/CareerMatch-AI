
from app.data_loader import load_jobs
from app.ranking import rank_jobs


def recommend_jobs(
    candidate_skills: list[str],
    top_k: int | None = None,
    dataset_path=None
) -> list[dict]:

    jobs = load_jobs(
        dataset_path
    ) if dataset_path is not None else load_jobs()

    recommendations = rank_jobs(
        candidate_skills=candidate_skills,
        jobs=jobs,
        top_k=top_k
    )

    return recommendations
