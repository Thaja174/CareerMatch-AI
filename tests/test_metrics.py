
import unittest

from evaluation.metrics import (
    dcg_at_k,
    ndcg_at_k,
    precision_at_k,
    recall_at_k,
)


class TestRankingMetrics(unittest.TestCase):

    def test_perfect_ranking_ndcg(self):
        relevance = [3, 2, 1, 0]

        score = ndcg_at_k(
            relevance,
            k=4,
            ideal_relevances=relevance
        )

        self.assertAlmostEqual(score, 1.0)

    def test_reversed_ranking_ndcg(self):
        actual = [0, 1, 2, 3]
        ideal = [3, 2, 1, 0]

        score = ndcg_at_k(
            actual,
            k=4,
            ideal_relevances=ideal
        )

        self.assertLess(score, 1.0)

    def test_precision_at_k(self):
        relevance = [3, 2, 1, 0, 3]

        score = precision_at_k(
            relevance,
            k=3,
            relevance_threshold=2
        )

        self.assertAlmostEqual(score, 2 / 3)

    def test_recall_at_k(self):
        actual = [3, 1, 0]
        ideal = [3, 2, 1, 0, 2]

        score = recall_at_k(
            actual,
            k=3,
            ideal_relevances=ideal,
            relevance_threshold=2
        )

        self.assertAlmostEqual(score, 1 / 3)

    def test_invalid_k(self):
        with self.assertRaises(ValueError):
            dcg_at_k([3, 2, 1], k=0)

    def test_ndcg_zero_relevance(self):
        score = ndcg_at_k(
            [0, 0, 0],
            k=3,
            ideal_relevances=[0, 0, 0]
        )

        self.assertEqual(score, 0.0)


    def test_recall_no_relevant_jobs(self):
        score = recall_at_k(
            [0, 0],
            k=2,
            ideal_relevances=[0, 0, 0]
        )

        self.assertEqual(score, 0.0)


    def test_precision_no_relevant_jobs(self):
        score = precision_at_k(
            [0, 1, 1],
            k=3,
            relevance_threshold=2
        )

        self.assertEqual(score, 0.0)


if __name__ == "__main__":
    unittest.main()
