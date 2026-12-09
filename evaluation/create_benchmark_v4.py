
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parent.parent
JOBS_PATH = ROOT / "data" / "jobs_v4.json"
OUTPUT_PATH = ROOT / "evaluation" / "benchmark_v4.json"

# Job order must match the order in jobs_v4.json.
JOB_IDS = [f"N{i}" for i in range(401, 421)]


CANDIDATES = [
    {
        "candidate_id": "B-C501",
        "profile": {
            "skills": [
                "Python", "LLM", "NLP", "Information Retrieval",
                "Embeddings", "FastAPI"
            ],
            "experience_level": "intern",
            "preferred_roles": [
                "AI Engineering", "Search Engineering",
                "NLP Engineering"
            ],
            "preferred_work_modes": ["remote", "hybrid"]
        },
        "scores": [
            3, 3, 2, 1, 0, 1, 0, 0, 0, 1,
            0, 1, 0, 1, 1, 3, 0, 1, 0, 2
        ]
    },
    {
        "candidate_id": "B-C502",
        "profile": {
            "skills": [
                "Python", "Java", "SQL", "REST APIs",
                "FastAPI", "Git", "Database Design"
            ],
            "experience_level": "intern",
            "preferred_roles": [
                "Backend Development", "Software Engineering",
                "Database Engineering"
            ],
            "preferred_work_modes": ["hybrid", "onsite"]
        },
        "scores": [
            1, 1, 1, 2, 3, 3, 0, 2, 0, 2,
            1, 1, 0, 1, 0, 0, 0, 1, 2, 1
        ]
    },
    {
        "candidate_id": "B-C503",
        "profile": {
            "skills": [
                "JavaScript", "React", "Node.js", "HTML",
                "CSS", "MongoDB", "REST APIs"
            ],
            "experience_level": "intern",
            "preferred_roles": [
                "Frontend Development", "Full Stack Development",
                "Backend Development"
            ],
            "preferred_work_modes": ["remote", "hybrid"]
        },
        "scores": [
            0, 0, 0, 1, 1, 0, 3, 3, 0, 0,
            0, 1, 0, 1, 0, 0, 0, 1, 3, 1
        ]
    },
    {
        "candidate_id": "B-C504",
        "profile": {
            "skills": [
                "SQL", "Statistics", "Power BI", "Excel",
                "Python", "Data Visualization", "Pandas"
            ],
            "experience_level": "intern",
            "preferred_roles": [
                "Business Intelligence", "Data Analytics",
                "Product Analytics"
            ],
            "preferred_work_modes": ["onsite", "remote"],
            "preferred_locations": ["coimbatore", "chennai"]
        },
        "scores": [
            0, 0, 1, 1, 0, 2, 0, 0, 3, 2,
            0, 0, 0, 0, 0, 1, 0, 3, 0, 0
        ]
    },
    {
        "candidate_id": "B-C505",
        "profile": {
            "skills": [
                "AWS", "Linux", "Docker", "Terraform",
                "CI/CD", "Networking", "Python"
            ],
            "experience_level": "intern",
            "preferred_roles": [
                "Cloud Engineering", "DevOps Engineering",
                "MLOps Engineering"
            ],
            "preferred_work_modes": ["hybrid", "onsite"]
        },
        "scores": [
            0, 0, 1, 1, 0, 0, 0, 0, 0, 1,
            3, 3, 1, 1, 0, 0, 1, 0, 0, 3
        ]
    },
    {
        "candidate_id": "B-C506",
        "profile": {
            "skills": [
                "Software Testing", "Pytest", "Selenium",
                "Python", "Web Security", "Cybersecurity",
                "REST APIs"
            ],
            "experience_level": "intern",
            "preferred_roles": [
                "Quality Assurance", "Cybersecurity",
                "Software Engineering"
            ],
            "preferred_work_modes": ["remote"],
            "required_work_mode": "remote"
        },
        "scores": [
            1, 1, 0, 2, 0, 0, 1, 1, 0, 0,
            0, 2, 0, 3, 0, 1, 0, 1, 0, 0
        ]
    },
    {
        "candidate_id": "B-C507",
        "profile": {
            "skills": [
                "Python", "Computer Vision", "OpenCV",
                "Deep Learning", "NumPy", "C",
                "Embedded Systems"
            ],
            "experience_level": "intern",
            "preferred_roles": [
                "Computer Vision", "Embedded Software",
                "Machine Learning"
            ],
            "preferred_work_modes": ["hybrid", "onsite"]
        },
        "scores": [
            1, 0, 2, 1, 0, 0, 0, 0, 0, 0,
            0, 0, 0, 1, 3, 1, 3, 0, 0, 1
        ]
    },
    {
        "candidate_id": "B-C508",
        "profile": {
            "skills": [
                "Python", "ETL", "SQL", "Pandas",
                "NLP", "Data Warehousing", "Linux"
            ],
            "experience_level": "junior",
            "preferred_roles": [
                "Data Engineering", "NLP Engineering",
                "Database Engineering"
            ],
            "preferred_work_modes": ["hybrid", "remote"]
        },
        "scores": [
            1, 1, 1, 1, 0, 2, 0, 0, 1, 3,
            1, 1, 0, 0, 1, 2, 0, 2, 0, 1
        ]
    }
]


def main():
    with JOBS_PATH.open("r", encoding="utf-8") as file:
        jobs = json.load(file)

    actual_job_ids = {job["job_id"] for job in jobs}

    if actual_job_ids != set(JOB_IDS):
        raise ValueError("V4 job IDs do not match expected IDs")

    benchmark_candidates = []

    for candidate in CANDIDATES:
        if len(candidate["scores"]) != len(JOB_IDS):
            raise ValueError(
                f"Incorrect number of scores for "
                f"{candidate['candidate_id']}"
            )

        relevance = dict(
            zip(JOB_IDS, candidate["scores"])
        )

        if set(relevance) != actual_job_ids:
            raise ValueError("Missing or unknown job judgments")

        if not all(
            isinstance(score, int)
            and not isinstance(score, bool)
            and score in range(4)
            for score in relevance.values()
        ):
            raise ValueError("Relevance scores must be integers 0–3")

        benchmark_candidates.append({
            "candidate_id": candidate["candidate_id"],
            "profile": candidate["profile"],
            "relevance": relevance
        })

    benchmark = {
        "benchmark_name": "CareerMatch AI Unseen Jobs V4",
        "description": (
            "New candidate profiles and unseen synthetic job "
            "descriptions. Initial rubric-based relevance "
            "judgments. Not an independent real-world evaluation."
        ),
        "candidates": benchmark_candidates
    }

    with OUTPUT_PATH.open("w", encoding="utf-8") as file:
        json.dump(benchmark, file, indent=2, ensure_ascii=False)

    print(f"Created: {OUTPUT_PATH}")
    print(f"Candidates: {len(benchmark_candidates)}")
    print(f"Jobs per candidate: {len(JOB_IDS)}")
    print(
        "Total relevance judgments:",
        len(benchmark_candidates) * len(JOB_IDS)
    )


if __name__ == "__main__":
    main()
