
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

TEXT_FIELDS = REQUIRED_FIELDS - {
    "required_skills",
    "preferred_skills"
}

VALID_WORK_MODES = {
    "remote",
    "hybrid",
    "onsite"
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

        # Validate required text fields
        for field in TEXT_FIELDS:

            value = job[field]

            if not isinstance(value, str) or not value.strip():
                raise ValueError(
                    f"{field} must be a non-empty string "
                    f"in job at index {index}"
                )

        # Validate job ID and duplicate IDs
        job_id = job["job_id"].strip()

        if job_id in job_ids:
            raise ValueError(
                f"Duplicate job_id: {job_id}"
            )

        job_ids.add(job_id)

        # Validate work mode
        work_mode = job["work_mode"].strip().lower()

        if work_mode not in VALID_WORK_MODES:
            raise ValueError(
                f"Invalid work_mode '{job['work_mode']}' "
                f"in job {job_id}. Expected remote, hybrid, or onsite"
            )

        # Validate skill lists
        for field in ["required_skills", "preferred_skills"]:

            skills = job[field]

            if not isinstance(skills, list):
                raise ValueError(
                    f"{field} must be a list in job {job_id}"
                )

            if not all(
                isinstance(skill, str) and skill.strip()
                for skill in skills
            ):
                raise ValueError(
                    f"{field} must contain only non-empty strings "
                    f"in job {job_id}"
                )

    return jobs


def load_jobs(path: str | Path = DATASET_PATH) -> list[dict]:

    path = Path(path)

    with path.open("r", encoding="utf-8") as file:
        jobs = json.load(file)

    return validate_jobs(jobs)
