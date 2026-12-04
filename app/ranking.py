
from app.scoring import score_job


def rank_jobs(
    candidate_skills: list[str],
    jobs: list[dict],
    top_k: int | None = None
) -> list[dict]:

    ranked_jobs = []

    for job in jobs:
        result = score_job(
            candidate_skills,
            job["required_skills"],
            job["preferred_skills"]
        )

        ranked_jobs.append({
            "job_id": job["job_id"],
            "title": job["title"],
            **result
        })

    ranked_jobs.sort(
        key=lambda job: job["score"],
        reverse=True
    )

    if top_k is not None:
        ranked_jobs = ranked_jobs[:top_k]

    return ranked_jobs
