
from app.candidate import CandidateProfile


def evaluate_preferences(
    candidate: CandidateProfile,
    job: dict
) -> dict:

    job_role = job.get("role_category", "").strip().lower()
    job_work_mode = job.get("work_mode", "").strip().lower()
    job_location = job.get("location", "").strip().lower()
    # Hard constraint filtering

    if candidate.required_work_mode is not None:
        if job_work_mode != candidate.required_work_mode:
            return {
                "eligible": False,
                "preference_score": 0.0,
                "matched_preferences": [],
                "missing_preferences": []
            }

    if candidate.required_location is not None:
        if job_location != candidate.required_location:
            return {
                "eligible": False,
                "preference_score": 0.0,
                "matched_preferences": [],
                "missing_preferences": []
            }

    matched = []
    missing = []
    specified_preferences = 0

    # Role preference

    if candidate.preferred_roles:
        specified_preferences += 1

        if job_role in candidate.preferred_roles:
            matched.append("role")
        else:
            missing.append("role")

    # Work mode preference

    if candidate.preferred_work_modes:
        specified_preferences += 1

        if job_work_mode in candidate.preferred_work_modes:
            matched.append("work_mode")
        else:
            missing.append("work_mode")

    # Location preference

    if candidate.preferred_locations:
        specified_preferences += 1

        if job_location in candidate.preferred_locations:
            matched.append("location")
        else:
            missing.append("location")

    if specified_preferences == 0:
        preference_score = 0.0
    else:
        preference_score = (
            len(matched) / specified_preferences
        )

    return {
        "eligible": True,
        "preference_score": round(preference_score, 4),
        "matched_preferences": matched,
        "missing_preferences": missing
    }
