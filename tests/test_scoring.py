
import unittest

from app.scoring import score_job


class TestJobScoring(unittest.TestCase):

    def test_weighted_score(self):
        result = score_job(
            ["Python", "SQL"],
            ["Python", "SQL", "ML"],
            ["Python", "FastAPI"]
        )

        self.assertEqual(result["required_coverage"], 0.6667)
        self.assertEqual(result["preferred_coverage"], 0.5)
        self.assertEqual(result["score"], 0.6334)

    def test_no_preferred_skills(self):
        result = score_job(
            ["Python"],
            ["Python", "SQL"],
            []
        )

        self.assertEqual(result["score"], 0.5)

    def test_no_required_skills(self):
        result = score_job(
            ["Python"],
            [],
            ["Python", "SQL"]
        )

        self.assertEqual(result["score"], 0.5)

    def test_no_skills(self):
        result = score_job(
            [],
            [],
            []
        )

        self.assertEqual(result["score"], 0.0)


if __name__ == "__main__":
    unittest.main()
