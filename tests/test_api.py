
import unittest
from unittest.mock import patch

from fastapi.testclient import TestClient

from app.main import app


client = TestClient(app)


class TestHealthEndpoint(unittest.TestCase):

    def test_health_returns_healthy_status(self):
        response = client.get("/health")

        self.assertEqual(response.status_code, 200)
        self.assertEqual(
            response.json(),
            {
                "status": "healthy",
                "service": "CareerMatch AI"
            }
        )


class TestRecommendationEndpoint(unittest.TestCase):

    @patch("app.main.recommend_jobs")
    def test_recommendation_returns_ranked_jobs(self, mock_recommend):
        mock_recommend.return_value = [
            {
                "job_id": "TEST001",
                "title": "AI Engineering Intern",
                "description": "Build AI-powered applications.",
                "required_skills": ["Python", "Machine Learning"],
                "preferred_skills": ["FastAPI"],
                "experience_level": "intern",
                "role_category": "AI Engineering",
                "location": "Remote",
                "work_mode": "remote",
                "company": "Test Company",
                "required_coverage": 1.0,
                "preferred_coverage": 1.0,
                "matched_required_skills": ["python", "machine learning"],
                "missing_required_skills": [],
                "matched_preferred_skills": ["fastapi"],
                "score": 0.9,
                "skill_score": 1.0,
                "preference_score": 0.8,
                "semantic_score": 0.7,
                "score_breakdown": {
                    "skill_score": 1.0,
                    "preference_score": 0.8,
                    "semantic_score": 0.7,
                    "skill_weight": 0.75,
                    "preference_weight": 0.2,
                    "semantic_weight": 0.05,
                    "skill_contribution": 0.75,
                    "preference_contribution": 0.16,
                    "semantic_contribution": 0.035,
                    "final_score": 0.945
                },
                "matched_preferences": ["role", "work_mode"],
                "missing_preferences": [],
                "match_summary": "Matched 2/2 required skills and 1/1 preferred skills.",
                "explanation": {
                    "job_id": "TEST001",
                    "reasons": ["Matches candidate skills"],
                    "matched_required_skills": ["python", "machine learning"],
                    "missing_required_skills": [],
                    "matched_preferred_skills": ["fastapi"],
                    "matched_preferences": ["role", "work_mode"],
                    "missing_preferences": [],
                    "match_summary": "Matched 2/2 required skills and 1/1 preferred skills.",
                    "score_breakdown": {
                        "skill_score": 1.0,
                        "preference_score": 0.8,
                        "semantic_score": 0.7,
                        "skill_weight": 0.75,
                        "preference_weight": 0.2,
                        "semantic_weight": 0.05,
                        "skill_contribution": 0.75,
                        "preference_contribution": 0.16,
                        "semantic_contribution": 0.035,
                        "final_score": 0.945
                    }
                }
            }
        ]

        response = client.post(
            "/recommend",
            json={
                "skills": ["Python", "FastAPI"],
                "experience_level": "beginner",
                "preferred_roles": ["AI Engineering"],
                "preferred_work_modes": ["remote"],
                "preferred_locations": ["Coimbatore"],
                "required_work_mode": None,
                "required_location": None,
                "top_k": 5
            }
        )

        self.assertEqual(response.status_code, 200)

        data = response.json()

        self.assertEqual(data["count"], 1)
        self.assertEqual(
            data["recommendations"][0]["job_id"],
            "TEST001"
        )

                # Response contract assertions
        self.assertEqual(data["candidate"]["skills"], ["python", "fastapi"])
        self.assertEqual(data["count"], len(data["recommendations"]))

        job = data["recommendations"][0]

        required_fields = {
            "job_id",
            "title",
            "score",
            "score_breakdown",
            "match_summary",
            "matched_required_skills",
            "missing_required_skills",
            "explanation",
        }

        self.assertTrue(required_fields.issubset(job.keys()))

        self.assertIsInstance(job["score"], float)
        self.assertIsInstance(job["score_breakdown"], dict)
        self.assertIsInstance(job["explanation"]["reasons"], list)

        self.assertEqual(
            job["explanation"]["job_id"],
            job["job_id"]
        )

        mock_recommend.assert_called_once()

        candidate = mock_recommend.call_args.kwargs["candidate_profile"]

        self.assertEqual(candidate.skills, ["python", "fastapi"])
        self.assertEqual(candidate.preferred_roles, ["ai engineering"])

    def test_invalid_work_mode_returns_422(self):
        response = client.post(
            "/recommend",
            json={
                "skills": ["Python"],
                "required_work_mode": "freelance"
            }
        )

        self.assertEqual(response.status_code, 422)

    def test_top_k_above_limit_returns_422(self):
        response = client.post(
            "/recommend",
            json={
                "skills": ["Python"],
                "top_k": 100
            }
        )

        self.assertEqual(response.status_code, 422)

    def test_invalid_required_location_returns_400(self):
        response = client.post(
            "/recommend",
            json={
                "skills": ["Python"],
                "required_location": " "
            }
        )

        self.assertEqual(response.status_code, 400)


if __name__ == "__main__":
    unittest.main()
