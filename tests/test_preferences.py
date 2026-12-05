
import unittest

from app.candidate import CandidateProfile
from app.preferences import evaluate_preferences


class TestPreferenceMatching(unittest.TestCase):

    def setUp(self):
        self.job = {
            "job_id": "T001",
            "title": "AI Engineering Intern",
            "role_category": "AI Engineering",
            "work_mode": "remote",
            "location": "Coimbatore"
        }

    def test_all_preferences_match(self):
        candidate = CandidateProfile(
            skills=["Python"],
            preferred_roles=["AI Engineering"],
            preferred_work_modes=["remote"],
            preferred_locations=["Coimbatore"]
        )

        result = evaluate_preferences(candidate, self.job)

        self.assertTrue(result["eligible"])
        self.assertEqual(result["preference_score"], 1.0)

    def test_partial_preference_match(self):
        candidate = CandidateProfile(
            skills=["Python"],
            preferred_roles=["AI Engineering"],
            preferred_work_modes=["onsite"]
        )

        result = evaluate_preferences(candidate, self.job)

        self.assertEqual(result["preference_score"], 0.5)

    def test_no_preferences(self):
        candidate = CandidateProfile(
            skills=["Python"]
        )

        result = evaluate_preferences(candidate, self.job)

        self.assertTrue(result["eligible"])
        self.assertEqual(result["preference_score"], 0.0)

    def test_required_work_mode_excludes_job(self):
        candidate = CandidateProfile(
            skills=["Python"],
            required_work_mode="onsite"
        )

        result = evaluate_preferences(candidate, self.job)

        self.assertFalse(result["eligible"])

    def test_required_location_excludes_job(self):
        candidate = CandidateProfile(
            skills=["Python"],
            required_location="Chennai"
        )

        result = evaluate_preferences(candidate, self.job)

        self.assertFalse(result["eligible"])

    def test_required_work_mode_allows_matching_job(self):
        candidate = CandidateProfile(
            skills=["Python"],
            required_work_mode="remote"
        )

        result = evaluate_preferences(candidate, self.job)

        self.assertTrue(result["eligible"])


if __name__ == "__main__":
    unittest.main()
