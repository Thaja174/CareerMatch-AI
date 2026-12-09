
from typing import Literal

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

from app.candidate import CandidateProfile
from app.recommendations import recommend_jobs


app = FastAPI(
    title="CareerMatch AI",
    description="Semantic Job Recommendation and Ranking Engine",
    version="0.1.0"
)


class RecommendationRequest(BaseModel):
    skills: list[str]

    experience_level: str | None = None

    preferred_roles: list[str] = Field(default_factory=list)

    preferred_work_modes: list[str] = Field(default_factory=list)

    preferred_locations: list[str] = Field(default_factory=list)

    required_work_mode: Literal["remote", "hybrid", "onsite"] | None = None

    required_location: str | None = None

    top_k: int = Field(default=5, ge=0, le=50)


@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "service": "CareerMatch AI"
    }


@app.post("/recommend")
def get_recommendations(request: RecommendationRequest):

    try:
        candidate = CandidateProfile(
            skills=request.skills,
            experience_level=request.experience_level,
            preferred_roles=request.preferred_roles,
            preferred_work_modes=request.preferred_work_modes,
            preferred_locations=request.preferred_locations,
            required_work_mode=request.required_work_mode,
            required_location=request.required_location
        )

        recommendations = recommend_jobs(
            candidate_profile=candidate,
            top_k=request.top_k
        )

    except ValueError as exc:
        raise HTTPException(
            status_code=400,
            detail=str(exc)
        ) from exc

    return {
        "candidate": {
            "skills": candidate.skills,
            "experience_level": candidate.experience_level,
            "preferred_roles": candidate.preferred_roles,
            "preferred_work_modes": candidate.preferred_work_modes,
            "preferred_locations": candidate.preferred_locations,
            "required_work_mode": candidate.required_work_mode,
            "required_location": candidate.required_location
        },
        "count": len(recommendations),
        "recommendations": recommendations
    }
