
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


    def test_preserves_original_job_metadata(self):
        jobs = [{
            "job_id": "T001",
            "title": "Python Intern",
            "description": "Build Python applications",
            "required_skills": ["Python"],
            "preferred_skills": ["FastAPI"],
            "company": "Test Company",
            "location": "Remote",
            "work_mode": "remote"
        }]

        results = rank_jobs(
            ["Python"],
            jobs
        )

        self.assertEqual(
            results[0]["description"],
            "Build Python applications"
        )

        self.assertEqual(
            results[0]["company"],
            "Test Company"
        )

        self.assertEqual(
            results[0]["work_mode"],
            "remote"
        )

    def test_includes_match_summary(self):
        jobs = [{
            "job_id": "T001",
            "title": "Python Intern",
            "required_skills": ["Python", "SQL"],
            "preferred_skills": ["FastAPI"]
        }]

        results = rank_jobs(
            ["Python"],
            jobs
        )

        self.assertEqual(
            results[0]["match_summary"],
            "Matched 1/2 required skills and 0/1 preferred skills."
        )


    def test_includes_score_breakdown(self):

        results = rank_jobs(
            ["Python", "ML", "FastAPI", "SQL"],
            self.jobs
        )

        breakdown = results[0]["score_breakdown"]

        self.assertIn("skill_score", breakdown)
        self.assertIn("preference_score", breakdown)
        self.assertIn("skill_contribution", breakdown)
        self.assertIn("preference_contribution", breakdown)
        self.assertIn("final_score", breakdown)

    def test_score_contributions_sum_to_final_score(self):

        results = rank_jobs(
            ["Python", "ML", "FastAPI", "SQL"],
            self.jobs
        )

        breakdown = results[0]["score_breakdown"]

        expected_score = (
            breakdown["skill_contribution"]
            + breakdown["preference_contribution"]
        )

        self.assertAlmostEqual(
            breakdown["final_score"],
            expected_score,
            places=4
        )

    def test_score_breakdown_matches_final_score(self):

        results = rank_jobs(
            ["Python", "ML", "FastAPI", "SQL"],
            self.jobs
        )

        for job in results:

            self.assertEqual(
                job["score"],
                job["score_breakdown"]["final_score"]
            )


if __name__ == "__main__":
    unittest.main()
