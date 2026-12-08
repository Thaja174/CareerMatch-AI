
import json
from pathlib import Path


JOB_IDS = [f"V{i}" for i in range(301, 321)]

# Relevance scale:
# 3 = strong fit
# 2 = good fit
# 1 = weak/transferable fit
# 0 = not relevant or violates a hard constraint

CANDIDATES = [
    {
        "candidate_id": "H-C401",
        "profile": {
            "skills": ["Python", "Machine Learning", "FastAPI", "NLP", "SQL"],
            "experience_level": "intern",
            "preferred_roles": ["AI Engineering", "NLP Engineering", "Machine Learning"],
            "preferred_work_modes": ["remote", "hybrid"],
        },
        "scores": [3, 2, 0, 1, 2, 0, 1, 0, 3, 2, 0, 2, 1, 1, 2, 0, 2, 0, 1, 2],
    },
    {
        "candidate_id": "H-C402",
        "profile": {
            "skills": ["Python", "SQL", "FastAPI", "Git", "Docker", "REST APIs"],
            "experience_level": "intern",
            "preferred_roles": ["Backend Development", "Software Engineering"],
            "preferred_work_modes": ["remote", "hybrid"],
        },
        "scores": [1, 3, 0, 1, 1, 1, 1, 2, 1, 2, 1, 3, 2, 1, 0, 0, 1, 0, 1, 2],
    },
    {
        "candidate_id": "H-C403",
        "profile": {
            "skills": ["JavaScript", "React", "HTML", "CSS", "Node.js", "MongoDB"],
            "experience_level": "intern",
            "preferred_roles": ["Frontend Development", "Full Stack Development"],
            "preferred_work_modes": ["remote"],
        },
        "scores": [0, 0, 3, 0, 0, 0, 1, 3, 0, 0, 0, 1, 1, 0, 0, 0, 0, 3, 2, 0],
    },
    {
        "candidate_id": "H-C404",
        "profile": {
            "skills": ["Python", "SQL", "Statistics", "Pandas", "Power BI", "Excel"],
            "experience_level": "intern",
            "preferred_roles": ["Data Analytics", "Business Intelligence"],
            "preferred_work_modes": ["onsite"],
            "preferred_locations": ["coimbatore"],
        },
        "scores": [1, 1, 0, 3, 2, 0, 1, 0, 0, 2, 0, 1, 0, 3, 1, 0, 2, 0, 1, 1],
    },
    {
        "candidate_id": "H-C405",
        "profile": {
            "skills": ["Linux", "Git", "Docker", "AWS", "CI/CD", "Python", "Networking"],
            "experience_level": "intern",
            "preferred_roles": ["DevOps Engineering", "Cloud Engineering"],
            "preferred_work_modes": ["onsite", "hybrid"],
            "required_work_mode": "onsite",
        },
        "scores": [0, 0, 0, 0, 0, 3, 0, 0, 0, 0, 2, 0, 0, 0, 0, 2, 0, 0, 0, 0],
    },
    {
        "candidate_id": "H-C406",
        "profile": {
            "skills": ["Python", "Software Testing", "Selenium", "Pytest", "SQL", "REST APIs"],
            "experience_level": "intern",
            "preferred_roles": ["Quality Assurance"],
            "preferred_work_modes": ["remote"],
            "required_work_mode": "remote",
        },
        "scores": [1, 1, 1, 1, 1, 0, 3, 2, 1, 1, 0, 2, 1, 1, 0, 0, 1, 1, 3, 1],
    },
    {
        "candidate_id": "H-C407",
        "profile": {
            "skills": ["Python", "SQL", "ETL", "Pandas", "Data Warehousing", "Linux", "Git"],
            "experience_level": "junior",
            "preferred_roles": ["Data Engineering"],
            "preferred_work_modes": ["hybrid"],
            "preferred_locations": ["chennai"],
        },
        "scores": [1, 2, 0, 1, 1, 1, 0, 0, 1, 3, 1, 2, 1, 1, 0, 0, 1, 0, 0, 3],
    },
    {
        "candidate_id": "H-C408",
        "profile": {
            "skills": ["Python", "Computer Vision", "Machine Learning", "OpenCV", "Deep Learning", "NumPy"],
            "experience_level": "intern",
            "preferred_roles": ["AI Engineering", "Machine Learning"],
            "preferred_work_modes": ["hybrid"],
            "preferred_locations": ["chennai"],
        },
        "scores": [2, 0, 0, 0, 2, 0, 0, 0, 1, 0, 0, 1, 0, 0, 3, 0, 2, 0, 0, 0],
    },
]


def main():
    candidates = []

    for candidate in CANDIDATES:
        scores = candidate.pop("scores")

        if len(scores) != len(JOB_IDS):
            raise ValueError(
                f"{candidate['candidate_id']} has {len(scores)} labels; "
                f"expected {len(JOB_IDS)}"
            )

        relevance = dict(zip(JOB_IDS, scores))

        if any(score not in range(4) for score in scores):
            raise ValueError("Relevance scores must be integers from 0 to 3")

        candidates.append({
            **candidate,
            "relevance": relevance,
        })

    output = {
        "benchmark_name": "CareerMatch AI Candidate Holdout V1",
        "description": (
            "New candidate profiles evaluated against the V3 job catalog. "
            "Candidate holdout, not an independent job-posting test set."
        ),
        "candidates": candidates,
    }

    path = Path("evaluation/benchmark_holdout_v1.json")
    path.write_text(
        json.dumps(output, indent=2),
        encoding="utf-8"
    )

    print(f"Created: {path}")
    print(f"Candidates: {len(candidates)}")
    print(f"Jobs per candidate: {len(JOB_IDS)}")
    print(f"Total relevance judgments: {len(candidates) * len(JOB_IDS)}")


if __name__ == "__main__":
    main()
