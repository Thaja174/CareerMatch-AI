
from app.normalization import normalize_skills


def match_required_skills(
    candidate_skills: list[str],
    required_skills: list[str]
) -> dict:

    candidate = normalize_skills(candidate_skills)
    required = normalize_skills(required_skills)

    matched = []
    missing = []

    for skill in required:
        if skill in candidate:
            matched.append(skill)
        else:
            missing.append(skill)

    if not required:
        coverage = 0.0
    else:
        coverage = len(matched) / len(required)

    return {
        "matched_skills": matched,
        "missing_skills": missing,
        "coverage": round(coverage, 4)
    }
