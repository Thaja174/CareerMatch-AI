
from email.mime import text
import unittest
from unittest.mock import Mock

from app.candidate import CandidateProfile
from app.semantic_matching import (
    build_candidate_text,
    build_job_text,
    calculate_semantic_score,
)


class TestSemanticMatching(unittest.TestCase):

    def setUp(self):
        self.candidate = CandidateProfile(
            skills=["Python", "FastAPI", "SQL"],
            experience_level="intern",
            preferred_roles=[
                "AI Engineering",
                "Backend Development"
            ]
        )

        self.job = {
            "job_id": "J001",
            "title": "AI Engineering Intern",
            "description": (
                "Build AI-powered applications "
                "and recommendation systems."
            ),
            "required_skills": [
                "Python",
                "Machine Learning"
            ],
            "preferred_skills": [
                "FastAPI",
                "SQL"
            ],
            "experience_level": "intern",
            "role_category": "AI Engineering"
        }

        self.mock_model = Mock()

    def test_build_candidate_text(self):
        text = build_candidate_text(self.candidate)

        self.assertIn("python", text)
        self.assertIn("fastapi", text)
        self.assertIn("ai engineering", text)
        self.assertIn("intern", text)

    def test_build_job_text(self):
        text = build_job_text(self.job)

        self.assertIn("AI Engineering Intern", text)
        self.assertIn("recommendation systems", text)
        self.assertIn("Machine Learning", text)
        self.assertIn("FastAPI", text)

    def test_candidate_without_information(self):
        candidate = CandidateProfile(skills=[])

        with self.assertRaises(ValueError):
            build_candidate_text(candidate)

    def test_job_without_information(self):
        with self.assertRaises(ValueError):
            build_job_text({})

    def test_calculate_semantic_score(self):
        self.mock_model.similarity.return_value = 0.75

        score = calculate_semantic_score(
            self.candidate,
            self.job,
            self.mock_model
        )

        self.assertEqual(score, 0.75)

        self.mock_model.similarity.assert_called_once()

    def test_semantic_score_is_float(self):
        self.mock_model.similarity.return_value = 0.62

        score = calculate_semantic_score(
            self.candidate,
            self.job,
            self.mock_model
        )

        self.assertIsInstance(score, float)


if __name__ == "__main__":
    unittest.main()
