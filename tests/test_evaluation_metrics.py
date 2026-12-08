
import unittest

from evaluation.metrics import (
    dcg_at_k,
    ndcg_at_k,
    precision_at_k,
    recall_at_k
)


class TestEvaluationMetrics(unittest.TestCase):

    def test_perfect_ranking(self):
        relevances = [3, 2, 1, 0]

        self.assertAlmostEqual(
            ndcg_at_k(relevances, 4),
            1.0
        )

    def test_worst_ranking(self):
        relevances = [0, 1, 2, 3]

        self.assertLess(
            ndcg_at_k(relevances, 4),
            1.0
        )

    def test_empty_relevance(self):
        relevances = [0, 0, 0]

        self.assertEqual(
            ndcg_at_k(relevances, 3),
            0.0
        )

    def test_top_k(self):
        relevances = [3, 2, 1, 0]

        self.assertAlmostEqual(
            ndcg_at_k(relevances, 1),
            1.0
        )

    def test_invalid_k(self):
        with self.assertRaises(ValueError):
            dcg_at_k([3, 2, 1], 0)

    def test_ideal_ranking_includes_excluded_jobs(self):
        # Actual ranking contains only two jobs.
        ranked_relevances = [2, 1]

        # The full benchmark also contains an excluded, highly relevant job.
        all_relevances = [3, 2, 1]

        score = ndcg_at_k(
            ranked_relevances,
            k=2,
            ideal_relevances=all_relevances
        )

        # The actual ranking cannot be perfect because relevance-3
        # job is missing from the results.
        self.assertLess(score, 1.0)

    def test_precision_at_k(self):
        relevances = [3, 1, 2, 0, 3]

        score = precision_at_k(
            relevances,
            k=3,
            relevance_threshold=2
        )

        self.assertAlmostEqual(score, 2 / 3)


    def test_recall_at_k(self):
        ranked_relevances = [3, 1, 2]
        all_relevances = [3, 1, 2, 0, 3]

        score = recall_at_k(
            ranked_relevances,
            k=3,
            ideal_relevances=all_relevances,
            relevance_threshold=2
        )

        self.assertAlmostEqual(score, 2 / 3)


    def test_precision_at_k_invalid_k(self):
        with self.assertRaises(ValueError):
            precision_at_k([3, 2], k=0)


    def test_recall_at_k_no_relevant_jobs(self):
        score = recall_at_k(
            [0, 1],
            k=2,
            ideal_relevances=[0, 1]
        )

        self.assertEqual(score, 0.0)

if __name__ == "__main__":
    unittest.main()
