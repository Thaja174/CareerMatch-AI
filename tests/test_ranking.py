import numpy as np
import unittest

from app import candidate
from app.ranking import rank_jobs
from app.candidate import CandidateProfile

class MockEmbeddingModel:

    def similarity(self, text1, text2):
        return 0.9

class CountingEmbeddingModel:

    def __init__(self):
        self.encoded_batches = []

    def encode_texts(self, texts):
        self.encoded_batches.append(texts)

        if "Candidate skills:" in texts[0]:
            return np.array([[1.0, 0.0]])

        return np.array([[0.9, 0.1]])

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

    def test_semantic_score_is_included(self):

        candidate = CandidateProfile(
            skills=["Python", "SQL"],
            experience_level="intern",
            preferred_roles=["Backend Development"]
        )

        results = rank_jobs(
            candidate_skills=None,
            jobs=self.jobs,
            candidate_profile=candidate,
            skill_weight=0.6,
            preference_weight=0.2,
            semantic_weight=0.2,
            embedding_model=MockEmbeddingModel()
        )

        for job in results:
            self.assertEqual(job["semantic_score"], 0.9)
            self.assertIn(
                "semantic_contribution",
                job["score_breakdown"]
            )

    def test_semantic_contribution_is_correct(self):

        candidate = CandidateProfile(
            skills=["Python"],
            experience_level="intern"
        )

        results = rank_jobs(
            candidate_skills=None,
            jobs=self.jobs,
            candidate_profile=candidate,
            skill_weight=0.6,
            preference_weight=0.2,
            semantic_weight=0.2,
            embedding_model=MockEmbeddingModel()
        )

        breakdown = results[0]["score_breakdown"]

        self.assertAlmostEqual(
            breakdown["semantic_contribution"],
            0.18,
            places=4
        )

    def test_semantic_score_requires_candidate_profile(self):

        with self.assertRaises(ValueError):

            rank_jobs(
                candidate_skills=["Python"],
                jobs=self.jobs,
                semantic_weight=0.2
            )

    def test_semantic_score_is_zero_when_disabled(self):

        results = rank_jobs(
            candidate_skills=["Python", "SQL"],
            jobs=self.jobs
        )

        for job in results:
            self.assertEqual(job["semantic_score"], 0.0)
            self.assertEqual(
                job["score_breakdown"]["semantic_contribution"],
                0.0
            )

    def test_rejects_negative_weight(self):
        with self.assertRaisesRegex(ValueError, "Weights cannot be negative"):
            rank_jobs(
                ["Python"],
                self.jobs,
                skill_weight=-0.1
            )

    def test_rejects_nan_weight(self):
        with self.assertRaisesRegex(ValueError, "Weights must be finite"):
            rank_jobs(
                ["Python"],
                self.jobs,
                skill_weight=float("nan")
            )

    def test_rejects_infinite_weight(self):
        with self.assertRaisesRegex(ValueError, "Weights must be finite"):
            rank_jobs(
                ["Python"],
                self.jobs,
                skill_weight=float("inf")
            )

    def test_rejects_string_weight(self):
        with self.assertRaisesRegex(ValueError, "Weights must be numeric"):
            rank_jobs(
                ["Python"],
                self.jobs,
                skill_weight="0.8"
            )

    def test_rejects_boolean_weight(self):
        with self.assertRaisesRegex(ValueError, "Weights must be numeric"):
            rank_jobs(
                ["Python"],
                self.jobs,
                skill_weight=True
            )

    def test_rejects_all_zero_weights(self):
        with self.assertRaisesRegex(
            ValueError,
            "At least one weight must be positive"
        ):
            rank_jobs(
                ["Python"],
                self.jobs,
                skill_weight=0,
                preference_weight=0,
                semantic_weight=0
            )

    def test_rejects_negative_top_k(self):
        with self.assertRaisesRegex(ValueError, "top_k cannot be negative"):
            rank_jobs(
                ["Python"],
                self.jobs,
                top_k=-1
            )

    def test_rejects_float_top_k(self):
        with self.assertRaisesRegex(
            ValueError,
            "top_k must be a non-negative integer"
        ):
            rank_jobs(
                ["Python"],
                self.jobs,
                top_k=2.5
            )

    def test_rejects_boolean_top_k(self):
        with self.assertRaisesRegex(
            ValueError,
            "top_k must be a non-negative integer"
        ):
            rank_jobs(
                ["Python"],
                self.jobs,
                top_k=True
            )

    def test_rejects_string_top_k(self):
        with self.assertRaisesRegex(
            ValueError,
            "top_k must be a non-negative integer"
        ):
            rank_jobs(
                ["Python"],
                self.jobs,
                top_k="2"
            )

    def test_top_k_zero_returns_empty_list(self):
        results = rank_jobs(
            ["Python"],
            self.jobs,
            top_k=0
        )

        self.assertEqual(results, [])

    def test_profile_uses_hybrid_default_weights(self):
        candidate = CandidateProfile(
            skills=["Python", "SQL"],
            experience_level="intern"
        )

        results = rank_jobs(
            candidate_skills=None,
            jobs=self.jobs,
            candidate_profile=candidate,
            embedding_model=MockEmbeddingModel()
        )

        for job in results:
            breakdown = job["score_breakdown"]

            self.assertEqual(breakdown["skill_weight"], 0.75)
            self.assertEqual(breakdown["preference_weight"], 0.20)
            self.assertEqual(breakdown["semantic_weight"], 0.05)

    def test_skill_only_uses_legacy_default_weights(self):
        results = rank_jobs(
            candidate_skills=["Python", "SQL"],
            jobs=self.jobs
        )

        for job in results:
            breakdown = job["score_breakdown"]

            self.assertEqual(breakdown["skill_weight"], 0.80)
            self.assertEqual(breakdown["preference_weight"], 0.20)
            self.assertEqual(breakdown["semantic_weight"], 0.0)


    def test_ranked_job_contains_matching_explanation(self):
        results = rank_jobs(
            ["Python", "ML", "FastAPI", "SQL"],
            self.jobs
        )

        self.assertTrue(results)

        ranked_job = results[0]
        explanation = ranked_job["explanation"]

        self.assertEqual(
            explanation["job_id"],
            ranked_job["job_id"]
        )

        self.assertTrue(explanation["reasons"])

        self.assertEqual(
            explanation["matched_required_skills"],
            ranked_job["matched_required_skills"]
        )

        self.assertEqual(
            explanation["score_breakdown"],
            ranked_job["score_breakdown"]
        )

    def test_candidate_embedding_is_reused_for_all_jobs(self):

        candidate = CandidateProfile(
            skills=["Python", "SQL"],
            experience_level="intern",
            preferred_roles=["Backend Development"]
        )

        embedding_model = CountingEmbeddingModel()

        results = rank_jobs(
            candidate_skills=None,
            jobs=self.jobs,
            candidate_profile=candidate,
            skill_weight=0.6,
            preference_weight=0.2,
            semantic_weight=0.2,
            embedding_model=embedding_model
        )

        # Candidate should be encoded once.
        self.assertEqual(
            len(embedding_model.encoded_batches),
            4
        )

        # First encoding batch should contain candidate text.
        self.assertEqual(
            len(embedding_model.encoded_batches[0]),
            1
        )

        self.assertIn(
            "Candidate skills:",
            embedding_model.encoded_batches[0][0]
        )

        # Remaining batches should contain individual job texts.
        for batch in embedding_model.encoded_batches[1:]:
            self.assertEqual(len(batch), 1)

        # Every job should receive the expected semantic score.
        for job in results:
            self.assertEqual(job["semantic_score"], 0.9)

if __name__ == "__main__":
    unittest.main()
