
import unittest

from app.recommendations import recommend_jobs
from app.candidate import CandidateProfile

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


    
    def test_candidate_profile_recommendations(self):

        candidate = CandidateProfile(
            skills=["Python", "Machine Learning"],
            preferred_roles=["ai engineering"],
            preferred_work_modes=["remote"]
        )

        results = recommend_jobs(
            candidate_profile=candidate
        )

        self.assertTrue(len(results) > 0)

        # Soft preferences should not exclude other jobs
        self.assertTrue(
            any(job["work_mode"] != "remote" for job in results)
        )

        # Matching AI Engineering + Remote gets full preference score
        self.assertEqual(
            results[0]["job_id"],
            "J001"
        )

        self.assertEqual(
            results[0]["preference_score"],
            1.0
        )


    def test_hard_constraints_exclude_jobs(self):

        candidate = CandidateProfile(
            skills=["Python"],
            required_work_mode="remote"
        )

        results = recommend_jobs(
            candidate_profile=candidate
        )

        self.assertTrue(
            all(job["work_mode"] == "remote" for job in results)
        )

    def test_preferences_affect_final_score(self):

        candidate = CandidateProfile(
            skills=["Python", "Machine Learning"],
            preferred_roles=["ai engineering"],
            preferred_work_modes=["remote"]
        )

        results = recommend_jobs(
            candidate_profile=candidate
        )

        self.assertTrue(
            all("preference_score" in job for job in results)
        )

        self.assertTrue(
            all("skill_score" in job for job in results)
        )


if __name__ == "__main__":
    unittest.main()
