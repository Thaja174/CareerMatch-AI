
import unittest

from fastapi.testclient import TestClient

from app.main import app


client = TestClient(app)


class TestRecommendationIntegration(unittest.TestCase):

    def test_recommendation_runs_real_pipeline(self):

        response = client.post(
            "/recommend",
            json={
                "skills": ["Python", "FastAPI"],
                "experience_level": "beginner",
                "preferred_roles": ["AI Engineering"],
                "preferred_work_modes": ["remote"],
                "preferred_locations": ["Coimbatore"],
                "required_work_mode": "remote",
                "required_location": None,
                "top_k": 5
            }
        )

        # API request succeeds
        self.assertEqual(response.status_code, 200)

        data = response.json()

        # Recommendations exist
        self.assertGreater(data["count"], 0)

        recommendations = data["recommendations"]

        # Count matches the actual returned results
        self.assertEqual(
            data["count"],
            len(recommendations)
        )

        # Only eligible remote jobs are returned
        for job in recommendations:
            self.assertEqual(job["work_mode"], "remote")

        # Ranking scores are descending
        scores = [
            job["score"]
            for job in recommendations
        ]

        self.assertEqual(
            scores,
            sorted(scores, reverse=True)
        )

        # Recommendations include explanations
        for job in recommendations:
            self.assertIn("explanation", job)
            self.assertIn("score_breakdown", job)
            self.assertIsInstance(
                job["explanation"]["reasons"],
                list
            )

        # Real sample dataset should return known job IDs
        returned_ids = {
            job["job_id"]
            for job in recommendations
        }

        self.assertTrue(
            returned_ids.issubset(
                {"J001", "J002", "J006"}
            )
        )


if __name__ == "__main__":
    unittest.main()
