
from app.candidate import CandidateProfile
from app.embeddings import SemanticEmbeddingModel


def build_candidate_text(
    candidate: CandidateProfile
) -> str:
    """
    Convert a candidate profile into descriptive text
    for semantic matching.
    """

    parts = []

    if candidate.skills:
        parts.append(
            f"Candidate skills: {', '.join(candidate.skills)}."
        )

    if candidate.preferred_roles:
        parts.append(
            "Preferred roles: "
            f"{', '.join(candidate.preferred_roles)}."
        )

    if candidate.experience_level:
        parts.append(
            f"Experience level: {candidate.experience_level}."
        )

    if not parts:
        raise ValueError(
            "Candidate profile has no semantic information"
        )

    return " ".join(parts)


def build_job_text(job: dict) -> str:
    """
    Convert a job dictionary into descriptive text
    for semantic matching.
    """

    parts = []

    if job.get("title"):
        parts.append(job["title"])

    if job.get("role_category"):
        parts.append(
            f"Role category: {job['role_category']}."
        )

    if job.get("description"):
        parts.append(job["description"])

    if job.get("required_skills"):
        parts.append(
            "Required skills: "
            f"{', '.join(job['required_skills'])}."
        )

    if job.get("preferred_skills"):
        parts.append(
            "Preferred skills: "
            f"{', '.join(job['preferred_skills'])}."
        )

    if job.get("experience_level"):
        parts.append(
            f"Experience level: {job['experience_level']}."
        )

    if not parts:
        raise ValueError(
            "Job has no semantic information"
        )

    return " ".join(parts)


def calculate_semantic_score(
    candidate: CandidateProfile,
    job: dict,
    embedding_model: SemanticEmbeddingModel
) -> float:
    """
    Calculate semantic similarity between a candidate
    profile and a job.

    Returns a cosine similarity score.
    """

    candidate_text = build_candidate_text(candidate)
    job_text = build_job_text(job)

    return embedding_model.similarity(
        candidate_text,
        job_text
    )
