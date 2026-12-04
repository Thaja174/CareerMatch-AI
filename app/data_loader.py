
import json
from pathlib import Path


DATASET_PATH = (
    Path(__file__).resolve().parent.parent
    / "data"
    / "sample_jobs.json"
)


REQUIRED_FIELDS = {
    "job_id",
    "title",
    "description",
    "required_skills",
    "preferred_skills",
    "experience_level",
    "role_category",
    "location",
    "work_mode",
    "company"
}


def validate_jobs(jobs: list) -> list[dict]:
    if not isinstance(jobs, list):
        raise ValueError("Dataset must contain a list of jobs")

    job_ids = set()

    for index, job in enumerate(jobs):

        if not isinstance(job, dict):
            raise ValueError(
                f"Job at index {index} must be an object"
            )

        missing_fields = REQUIRED_FIELDS - job.keys()

        if missing_fields:
            raise ValueError(
                f"Job at index {index} is missing fields: "
                f"{sorted(missing_fields)}"
            )

        if not isinstance(job["job_id"], str) or not job["job_id"].strip():
            raise ValueError(
                f"Job at index {index} has an invalid job_id"
            )

        if job["job_id"] in job_ids:
            raise ValueError(
                f"Duplicate job_id: {job['job_id']}"
            )

        job_ids.add(job["job_id"])

        for field in ["required_skills", "preferred_skills"]:

            skills = job[field]

            if not isinstance(skills, list):
                raise ValueError(
                    f"{field} must be a list in job {job['job_id']}"
                )

            if not all(isinstance(skill, str) for skill in skills):
                raise ValueError(
                    f"{field} must contain only strings "
                    f"in job {job['job_id']}"
                )

    return jobs


def load_jobs(path: str | Path = DATASET_PATH) -> list[dict]:

    path = Path(path)

    with path.open("r", encoding="utf-8") as file:
        jobs = json.load(file)

    return validate_jobs(jobs)
