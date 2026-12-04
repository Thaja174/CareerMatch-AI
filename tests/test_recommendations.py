
import unittest

from app.recommendations import recommend_jobs


class TestRecommendations(unittest.TestCase):

    def test_recommendations_load_real_dataset(self):
        results = recommend_jobs(
            ["Python", "Machine Learning", "FastAPI", "SQL"]
        )

        self.assertEqual(len(results), 6)

        self.assertEqual(
            results[0]["job_id"],
            "J001"
        )

    def test_top_k_recommendations(self):
        results = recommend_jobs(
            ["Python", "SQL"],
            top_k=3
        )

        self.assertEqual(len(results), 3)

    def test_results_are_ranked(self):
        results = recommend_jobs(
            ["Python", "SQL", "FastAPI"]
        )

        scores = [job["score"] for job in results]

        self.assertEqual(
            scores,
            sorted(scores, reverse=True)
        )

    def test_empty_candidate_skills(self):
        results = recommend_jobs([])

        self.assertEqual(len(results), 6)

        self.assertTrue(
            all(job["score"] == 0.0 for job in results)
        )


if __name__ == "__main__":
    unittest.main()
