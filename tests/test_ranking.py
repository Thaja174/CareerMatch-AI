
import unittest

from app.ranking import rank_jobs


class TestJobRanking(unittest.TestCase):

    def setUp(self):
        self.jobs = [
            {
                "job_id": "J001",
                "title": "AI Intern",
                "required_skills": ["Python", "ML"],
                "preferred_skills": ["FastAPI", "SQL"]
            },
            {
                "job_id": "J002",
                "title": "Backend Intern",
                "required_skills": ["Python", "SQL"],
                "preferred_skills": ["FastAPI"]
            },
            {
                "job_id": "J003",
                "title": "Data Analyst",
                "required_skills": ["Python", "SQL", "Statistics"],
                "preferred_skills": ["Pandas"]
            }
        ]

    def test_jobs_are_ranked_descending(self):
        results = rank_jobs(
            ["Python", "SQL", "FastAPI", "ML"],
            self.jobs
        )

        scores = [job["score"] for job in results]

        self.assertEqual(
            scores,
            sorted(scores, reverse=True)
        )

    def test_best_job_is_first(self):
        results = rank_jobs(
            ["Python", "ML", "FastAPI", "SQL"],
            self.jobs
        )

        self.assertEqual(results[0]["job_id"], "J001")

    def test_top_k(self):
        results = rank_jobs(
            ["Python", "SQL", "FastAPI"],
            self.jobs,
            top_k=2
        )

        self.assertEqual(len(results), 2)

    def test_empty_job_list(self):
        results = rank_jobs(
            ["Python", "SQL"],
            []
        )

        self.assertEqual(results, [])

    def test_all_jobs_are_returned(self):
        results = rank_jobs(
            ["Python", "SQL"],
            self.jobs
        )

        self.assertEqual(len(results), 3)


if __name__ == "__main__":
    unittest.main()
