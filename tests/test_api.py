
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
                "score": 0.9,
                "explanation": {
                    "reasons": ["Matches candidate skills"]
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
