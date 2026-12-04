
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

        matched_required = len(
            result["matched_required_skills"]
        )

        total_required = len(
            job["required_skills"]
        )

        matched_preferred = len(
            result["matched_preferred_skills"]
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
            **result,
            "match_summary": match_summary
        })

    ranked_jobs.sort(
        key=lambda job: job["score"],
        reverse=True
    )

    if top_k is not None:
        ranked_jobs = ranked_jobs[:top_k]

    return ranked_jobs
