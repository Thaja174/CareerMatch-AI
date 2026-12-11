
from typing import Literal

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

from app.candidate import CandidateProfile
from app.recommendations import recommend_jobs
from fastapi.middleware.cors import CORSMiddleware


app = FastAPI(
    title="CareerMatch AI",
    description="Semantic Job Recommendation and Ranking Engine",
    version="0.1.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=False,
    allow_methods=["GET", "POST"],
    allow_headers=["Content-Type"],
)

class RecommendationRequest(BaseModel):
    skills: list[str]

    experience_level: str | None = None

    preferred_roles: list[str] = Field(default_factory=list)

    preferred_work_modes: list[str] = Field(default_factory=list)

    preferred_locations: list[str] = Field(default_factory=list)

    required_work_mode: Literal["remote", "hybrid", "onsite"] | None = None

    required_location: str | None = None

    top_k: int = Field(default=5, ge=1, le=50)

class CandidateResponse(BaseModel):
    skills: list[str]
    experience_level: str | None
    preferred_roles: list[str]
    preferred_work_modes: list[str]
    preferred_locations: list[str]
    required_work_mode: str | None
    required_location: str | None


class JobExplanationResponse(BaseModel):
    job_id: str
    reasons: list[str]
    matched_required_skills: list[str]
    missing_required_skills: list[str]
    matched_preferred_skills: list[str]
    matched_preferences: list[str]
    missing_preferences: list[str]
    match_summary: str
    score_breakdown: dict[str, float]


class JobRecommendationResponse(BaseModel):
    job_id: str
    title: str
    description: str
    required_skills: list[str]
    preferred_skills: list[str]
    experience_level: str
    role_category: str
    location: str
    work_mode: str
    company: str

    required_coverage: float
    preferred_coverage: float

    matched_required_skills: list[str]
    missing_required_skills: list[str]
    matched_preferred_skills: list[str]

    score: float
    skill_score: float
    preference_score: float
    semantic_score: float

    score_breakdown: dict[str, float]

    matched_preferences: list[str]
    missing_preferences: list[str]

    match_summary: str
    explanation: JobExplanationResponse


class RecommendationResponse(BaseModel):
    candidate: CandidateResponse
    count: int
    recommendations: list[JobRecommendationResponse]

@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "service": "CareerMatch AI"
    }


@app.post(
    "/recommend",
    response_model=RecommendationResponse
)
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
