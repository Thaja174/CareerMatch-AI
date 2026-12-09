
import unittest

from app.explanations import explain_recommendation


class TestRecommendationExplanations(unittest.TestCase):

    def test_explanation_reports_matched_and_missing_skills(self):
        ranked_job = {
            "job_id": "J101",
            "matched_required_skills": ["Python", "FastAPI"],
            "missing_required_skills": ["Docker"],
            "matched_preferred_skills": ["SQL"],
            "matched_preferences": ["Remote"],
            "missing_preferences": ["Backend Development"],
            "match_summary": "Matched 2/3 required skills.",
            "score_breakdown": {
                "skill_score": 0.8,
                "preference_score": 0.5,
                "semantic_score": 0.7,
                "final_score": 0.75
            }
        }

        explanation = explain_recommendation(ranked_job)

        self.assertEqual(explanation["job_id"], "J101")
        self.assertEqual(
            explanation["matched_required_skills"],
            ["Python", "FastAPI"]
        )
        self.assertEqual(
            explanation["missing_required_skills"],
            ["Docker"]
        )
        self.assertEqual(
            explanation["matched_preferences"],
            ["Remote"]
        )
        self.assertEqual(
            explanation["score_breakdown"]["final_score"],
            0.75
        )

    def test_explanation_contains_reason_for_match(self):
        ranked_job = {
            "job_id": "J102",
            "matched_required_skills": ["Python"],
            "missing_required_skills": [],
            "matched_preferred_skills": [],
            "matched_preferences": [],
            "missing_preferences": [],
            "match_summary": "Matched 1/1 required skills.",
            "score_breakdown": {}
        }

        explanation = explain_recommendation(ranked_job)

        self.assertTrue(explanation["reasons"])
        self.assertIn("Python", explanation["reasons"][0])

    def test_explanation_mentions_missing_skills_and_preferences(self):
        ranked_job = {
            "job_id": "J103",
            "matched_required_skills": ["Python"],
            "missing_required_skills": ["Docker"],
            "matched_preferred_skills": [],
            "matched_preferences": [],
            "missing_preferences": ["Remote"],
            "match_summary": "Matched 1/2 required skills.",
            "score_breakdown": {}
        }

        explanation = explain_recommendation(ranked_job)

        self.assertTrue(
            any("Docker" in reason for reason in explanation["reasons"])
        )
        self.assertTrue(
            any("Remote" in reason for reason in explanation["reasons"])
        )


if __name__ == "__main__":
    unittest.main()
