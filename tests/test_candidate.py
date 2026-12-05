
import unittest

from app.candidate import CandidateProfile


class TestCandidateProfile(unittest.TestCase):

    def test_normalizes_skills(self):
        candidate = CandidateProfile(
            skills=["Python", " SQL ", "Python"]
        )

        self.assertEqual(
            candidate.skills,
            ["python", "sql"]
        )

    def test_empty_preferences(self):
        candidate = CandidateProfile(
            skills=["Python"]
        )

        self.assertEqual(candidate.preferred_roles, [])
        self.assertEqual(candidate.preferred_locations, [])
        self.assertEqual(candidate.preferred_work_modes, [])

    def test_normalizes_preferences(self):
        candidate = CandidateProfile(
            skills=["Python"],
            preferred_roles=["AI Engineering", " AI Engineering "],
            preferred_work_modes=["Remote"]
        )

        self.assertEqual(
            candidate.preferred_roles,
            ["ai engineering"]
        )

        self.assertEqual(
            candidate.preferred_work_modes,
            ["remote"]
        )

    def test_invalid_work_mode(self):
        with self.assertRaises(ValueError):
            CandidateProfile(
                skills=["Python"],
                required_work_mode="freelance"
            )

    def test_rejects_invalid_skill_type(self):
        with self.assertRaises(ValueError):
            CandidateProfile(
                skills=["Python", 123]
            )


if __name__ == "__main__":
    unittest.main()
