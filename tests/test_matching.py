
import unittest

from app.matching import match_required_skills


class TestRequiredSkillMatching(unittest.TestCase):

    def test_partial_match(self):
        result = match_required_skills(
            ["Python", "FastAPI", "SQL"],
            ["Python", "Machine Learning", "SQL"]
        )

        self.assertEqual(
            result["matched_skills"],
            ["python", "sql"]
        )

        self.assertEqual(
            result["missing_skills"],
            ["machine learning"]
        )

        self.assertEqual(result["coverage"], 0.6667)

    def test_perfect_match(self):
        result = match_required_skills(
            ["Python", "SQL"],
            ["Python", "SQL"]
        )

        self.assertEqual(result["coverage"], 1.0)
        self.assertEqual(result["missing_skills"], [])

    def test_no_match(self):
        result = match_required_skills(
            ["Java", "C++"],
            ["Python", "SQL"]
        )

        self.assertEqual(result["coverage"], 0.0)
        self.assertEqual(len(result["matched_skills"]), 0)

    def test_no_requirements(self):
        result = match_required_skills(
            ["Python", "SQL"],
            []
        )

        self.assertEqual(result["coverage"], 0.0)
        self.assertEqual(result["missing_skills"], [])


if __name__ == "__main__":
    unittest.main()
