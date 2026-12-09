
import json
import math
import tempfile
import unittest

from pathlib import Path
from unittest.mock import patch, MagicMock


from evaluation.evaluator import evaluate_benchmark

class TestBenchmarkEvaluator(unittest.TestCase):

    def setUp(self):
        self.jobs = [
            {
                "job_id": "job_1",
                "title": "Python Developer",
                "skills": ["python"],
            },
            {
                "job_id": "job_2",
                "title": "Backend Developer",
                "skills": ["python", "fastapi"],
            },
            {
                "job_id": "job_3",
                "title": "Frontend Developer",
                "skills": ["javascript", "react"],
            },
        ]

        self.candidates = [
            {
                "candidate_id": "candidate_1",
                "profile": {
                    "skills": ["python"],
                },
                "relevance": {
                    "job_1": 3,
                    "job_2": 2,
                    "job_3": 0,
                },
            },
            {
                "candidate_id": "candidate_2",
                "profile": {
                    "skills": ["javascript"],
                },
                "relevance": {
                    "job_1": 0,
                    "job_2": 1,
                    "job_3": 3,
                },
            },
        ]

    def create_benchmark(self, candidates):
        temp_file = tempfile.NamedTemporaryFile(
            mode="w",
            encoding="utf-8",
            suffix=".json",
            delete=False,
        )

        json.dump(
            {"candidates": candidates},
            temp_file,
        )

        temp_file.close()

        self.addCleanup(
            lambda: Path(temp_file.name).unlink(missing_ok=True)
        )

        return temp_file.name

    @patch("evaluation.evaluator.load_jobs")
    @patch("evaluation.evaluator.rank_jobs")
    def test_valid_benchmark_returns_results(
        self,
        mock_rank_jobs,
        mock_load_jobs,
    ):
        mock_load_jobs.return_value = self.jobs

        mock_rank_jobs.return_value = self.jobs

        benchmark_path = self.create_benchmark(
            self.candidates
        )

        result = evaluate_benchmark(
            benchmark_path=benchmark_path,
            skill_weight=0.8,
            preference_weight=0.2,
            semantic_weight=0.0,
        )

        self.assertEqual(
            result["candidate_count"],
            2,
        )

        self.assertIn(
            "mean_ndcg",
            result,
        )

        self.assertIn(
            "mean_precision",
            result,
        )

        self.assertIn(
            "mean_recall",
            result,
        )

        self.assertEqual(
            len(result["candidate_results"]),
            2,
        )

        self.assertEqual(
            result["configuration"]["skill_weight"],
            0.8,
        )

    @patch("evaluation.evaluator.load_jobs")
    def test_missing_relevance_judgments_raise_error(
        self,
        mock_load_jobs,
    ):
        mock_load_jobs.return_value = self.jobs

        invalid_candidate = {
            "candidate_id": "candidate_1",
            "profile": {
                "skills": ["python"],
            },
            "relevance": {
                "job_1": 3,
                "job_2": 2,
            },
        }

        benchmark_path = self.create_benchmark(
            [invalid_candidate]
        )

        with self.assertRaises(ValueError):
            evaluate_benchmark(
                benchmark_path=benchmark_path,
                semantic_weight=0.0,
            )

    @patch("evaluation.evaluator.load_jobs")
    def test_unknown_job_ids_raise_error(
        self,
        mock_load_jobs,
    ):
        mock_load_jobs.return_value = self.jobs

        invalid_candidate = {
            "candidate_id": "candidate_1",
            "profile": {
                "skills": ["python"],
            },
            "relevance": {
                "job_1": 3,
                "job_2": 2,
                "job_3": 0,
                "unknown_job": 3,
            },
        }

        benchmark_path = self.create_benchmark(
            [invalid_candidate]
        )

        with self.assertRaises(ValueError):
            evaluate_benchmark(
                benchmark_path=benchmark_path,
                semantic_weight=0.0,
            )

    @patch("evaluation.evaluator.load_jobs")
    @patch("evaluation.evaluator.rank_jobs")
    def test_ranked_job_ids_and_relevances_match(
        self,
        mock_rank_jobs,
        mock_load_jobs,
    ):
        mock_load_jobs.return_value = self.jobs

        mock_rank_jobs.return_value = [
            self.jobs[1],
            self.jobs[0],
            self.jobs[2],
        ]

        benchmark_path = self.create_benchmark(
            [self.candidates[0]]
        )

        result = evaluate_benchmark(
            benchmark_path=benchmark_path,
            semantic_weight=0.0,
        )

        candidate_result = result["candidate_results"][0]

        self.assertEqual(
            candidate_result["ranked_job_ids"],
            ["job_2", "job_1", "job_3"],
        )

        self.assertEqual(
            candidate_result["ranked_relevances"],
            [2, 3, 0],
        )

    @patch("evaluation.evaluator.load_jobs")
    def test_empty_candidates_return_zero_metrics(
        self,
        mock_load_jobs,
    ):
        mock_load_jobs.return_value = self.jobs

        benchmark_path = self.create_benchmark([])

        result = evaluate_benchmark(
            benchmark_path=benchmark_path,
            semantic_weight=0.0,
        )

        self.assertEqual(
            result["candidate_count"],
            0,
        )

        self.assertEqual(
            result["mean_ndcg"],
            0.0,
        )

        self.assertEqual(
            result["mean_precision"],
            0.0,
        )

        self.assertEqual(
            result["mean_recall"],
            0.0,
        )

        self.assertEqual(
            result["candidate_results"],
            [],
        )

    @patch("evaluation.evaluator.rank_jobs")
    @patch("evaluation.evaluator.load_jobs")
    def test_semantic_model_is_passed_to_ranking(
        self,
        mock_load_jobs,
        mock_rank_jobs,
    ):
        mock_load_jobs.return_value = self.jobs

        mock_rank_jobs.return_value = self.jobs

        mock_embedding_model = MagicMock()

        benchmark_path = self.create_benchmark(
            [self.candidates[0]]
        )

        evaluate_benchmark(
            benchmark_path=benchmark_path,
            semantic_weight=0.2,
            embedding_model=mock_embedding_model,
        )

        mock_rank_jobs.assert_called_once()

        call_kwargs = mock_rank_jobs.call_args.kwargs

        self.assertIs(
            call_kwargs["embedding_model"],
            mock_embedding_model,
        )

        self.assertEqual(
            call_kwargs["semantic_weight"],
            0.2,
        )

    @patch("evaluation.evaluator.load_jobs")
    @patch("evaluation.evaluator.rank_jobs")
    def test_ndcg_is_calculated_against_ideal_ranking(
        self,
        mock_rank_jobs,
        mock_load_jobs,
    ):
        mock_load_jobs.return_value = self.jobs

        # Deliberately return the jobs in a poor ranking order.
        mock_rank_jobs.return_value = [
            self.jobs[2],  # Relevance 0
            self.jobs[1],  # Relevance 2
            self.jobs[0],  # Relevance 3
        ]

        benchmark_path = self.create_benchmark(
            [self.candidates[0]]
        )

        result = evaluate_benchmark(
            benchmark_path=benchmark_path,
            k=3,
            semantic_weight=0.0,
        )

        candidate_result = result["candidate_results"][0]

        # Independently calculate expected DCG.
        actual_dcg = (
            3 / math.log2(3)
            + 7 / math.log2(4)
        )

        ideal_dcg = (
            7
            + 3 / math.log2(3)
        )

        expected_ndcg = actual_dcg / ideal_dcg

        self.assertAlmostEqual(
            candidate_result["ndcg"],
            expected_ndcg,
            places=4,
        )

    @patch("evaluation.evaluator.load_jobs")
    def test_invalid_relevance_score_raises_error(
        self,
        mock_load_jobs,
    ):
        mock_load_jobs.return_value = self.jobs

        invalid_candidate = {
            "candidate_id": "candidate_1",
            "profile": {"skills": ["python"]},
            "relevance": {
                "job_1": 3,
                "job_2": 4,
                "job_3": 0,
            },
        }

        benchmark_path = self.create_benchmark(
            [invalid_candidate]
        )

        with self.assertRaisesRegex(
            ValueError,
            "Invalid relevance score",
        ):
            evaluate_benchmark(
                benchmark_path=benchmark_path,
                semantic_weight=0.0,
            )

    @patch("evaluation.evaluator.load_jobs")
    def test_negative_relevance_score_raises_error(
        self,
        mock_load_jobs,
    ):
        mock_load_jobs.return_value = self.jobs

        invalid_candidate = {
            "candidate_id": "candidate_1",
            "profile": {"skills": ["python"]},
            "relevance": {
                "job_1": 3,
                "job_2": -1,
                "job_3": 0,
            },
        }

        benchmark_path = self.create_benchmark(
            [invalid_candidate]
        )

        with self.assertRaisesRegex(
            ValueError,
            "Invalid relevance score",
        ):
            evaluate_benchmark(
                benchmark_path=benchmark_path,
                semantic_weight=0.0,
            )

    def test_invalid_k_raises_error(self):

        with self.assertRaisesRegex(
            ValueError,
            "k must be a positive integer",
        ):
            evaluate_benchmark(
                benchmark_path="unused.json",
                k=0,
            )

    def test_invalid_k_values_raise_error(self):

        invalid_values = [0, -1, 2.5, True]

        for invalid_k in invalid_values:
            with self.subTest(k=invalid_k):
                with self.assertRaisesRegex(
                    ValueError,
                    "k must be a positive integer",
                ):
                    evaluate_benchmark(
                        benchmark_path="unused.json",
                        k=invalid_k,
                    )

    @patch("evaluation.evaluator.load_jobs")
    @patch("evaluation.evaluator.rank_jobs")
    def test_ndcg_uses_eligible_jobs_for_ideal_relevance_set(
        self,
        mock_rank_jobs,
        mock_load_jobs,
    ):
        mock_load_jobs.return_value = self.jobs

        # Actual ranking only returns two jobs.
        mock_rank_jobs.return_value = [
            self.jobs[0],  # Relevance 3
            self.jobs[2],  # Relevance 0
        ]

        benchmark_path = self.create_benchmark(
            [self.candidates[0]]
        )

        result = evaluate_benchmark(
            benchmark_path=benchmark_path,
            k=2,
            semantic_weight=0.0,
        )

        candidate_result = result["candidate_results"][0]

        # Actual DCG = 7 because the returned ranking has
        # relevance 3 at rank 1 and relevance 0 at rank 2.
        # Ideal DCG includes the unreturned job with relevance 2.
        expected_ndcg = 7 / (
            7 + 3 / math.log2(3)
        )

        self.assertAlmostEqual(
            candidate_result["ndcg"],
            expected_ndcg,
            places=4,
        )

    @patch("evaluation.evaluator.load_jobs")
    @patch("evaluation.evaluator.rank_jobs")
    def test_ineligible_jobs_are_excluded_from_ideal_ndcg(
        self,
        mock_rank_jobs,
        mock_load_jobs,
    ):
        jobs = [
            {
                "job_id": "job_1",
                "title": "Remote Python Developer",
                "required_skills": ["python"],
                "preferred_skills": [],
                "role_category": "backend",
                "work_mode": "remote",
                "location": "coimbatore",
            },
            {
                "job_id": "job_2",
                "title": "Remote Backend Developer",
                "required_skills": ["python"],
                "preferred_skills": [],
                "role_category": "backend",
                "work_mode": "remote",
                "location": "coimbatore",
            },
            {
                "job_id": "job_3",
                "title": "Onsite Python Developer",
                "required_skills": ["python"],
                "preferred_skills": [],
                "role_category": "backend",
                "work_mode": "onsite",
                "location": "coimbatore",
            },
        ]

        mock_load_jobs.return_value = jobs

        # Poor ranking: relevance 1 before relevance 3.
        mock_rank_jobs.return_value = [
            jobs[0],
            jobs[1],
        ]

        candidate = {
            "candidate_id": "remote_candidate",
            "profile": {
                "skills": ["python"],
                "required_work_mode": "remote",
            },
            "relevance": {
                "job_1": 1,
                "job_2": 3,
                "job_3": 3,
            },
        }

        benchmark_path = self.create_benchmark([candidate])

        result = evaluate_benchmark(
            benchmark_path=benchmark_path,
            k=2,
            semantic_weight=0.0,
        )

        candidate_result = result["candidate_results"][0]

        # Ideal ranking includes only eligible jobs:
        # job_2 (relevance 3), job_1 (relevance 1).
        ideal_dcg = 7 + 1 / math.log2(3)

        # Actual ranking: job_1 (relevance 1), job_2 (relevance 3).
        actual_dcg = 1 + 7 / math.log2(3)

        expected_ndcg = actual_dcg / ideal_dcg

        self.assertAlmostEqual(
            candidate_result["ndcg"],
            expected_ndcg,
            places=4,
        )

        # Verify the onsite job never reached the ranking engine.
        ranked_input_jobs = mock_rank_jobs.call_args.kwargs["jobs"]

        self.assertEqual(
            [job["job_id"] for job in ranked_input_jobs],
            ["job_1", "job_2"],
        )

if __name__ == "__main__":
    unittest.main()
