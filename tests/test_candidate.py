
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


    def test_normalizes_experience_level(self):
        candidate = CandidateProfile(
            skills=["Python"],
            experience_level=" Entry Level "
        )

        self.assertEqual(
            candidate.experience_level,
            "entry level"
        )

    def test_empty_experience_level_becomes_none(self):
        candidate = CandidateProfile(
            skills=["Python"],
            experience_level="   "
        )

        self.assertIsNone(candidate.experience_level)

    def test_rejects_invalid_experience_level_type(self):
        with self.assertRaisesRegex(
            ValueError,
            "Experience level must be a string"
        ):
            CandidateProfile(
                skills=["Python"],
                experience_level=123
            )

    def test_rejects_non_list_preferences(self):
        with self.assertRaisesRegex(
            ValueError,
            "Preferences must be a list"
        ):
            CandidateProfile(
                skills=["Python"],
                preferred_roles="backend"
            )

    def test_rejects_invalid_preference_type(self):
        with self.assertRaisesRegex(
            ValueError,
            "Preferences must contain strings"
        ):
            CandidateProfile(
                skills=["Python"],
                preferred_roles=["backend", 123]
            )

    def test_normalizes_required_location(self):
        candidate = CandidateProfile(
            skills=["Python"],
            required_location=" Coimbatore "
        )

        self.assertEqual(
            candidate.required_location,
            "coimbatore"
        )

    def test_rejects_empty_required_location(self):
        with self.assertRaisesRegex(
            ValueError,
            "Required location cannot be empty"
        ):
            CandidateProfile(
                skills=["Python"],
                required_location="   "
            )


if __name__ == "__main__":
    unittest.main()
