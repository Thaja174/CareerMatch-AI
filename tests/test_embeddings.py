import unittest
from unittest.mock import Mock, patch

import numpy as np

from app.embeddings import SemanticEmbeddingModel


class TestSemanticEmbeddingModel(unittest.TestCase):

    @patch("app.embeddings.SentenceTransformer")
    def setUp(self, mock_transformer):
        self.mock_model = Mock()
        mock_transformer.return_value = self.mock_model

        self.embedding_model = SemanticEmbeddingModel()

    def test_encode_texts_returns_vectors(self):
        self.mock_model.encode.return_value = np.array([
            [1.0, 0.0],
            [0.0, 1.0]
        ])

        embeddings = self.embedding_model.encode_texts([
            "Python developer",
            "Java developer"
        ])

        self.assertEqual(embeddings.shape, (2, 2))

    def test_encode_texts_rejects_empty_list(self):
        with self.assertRaises(ValueError):
            self.embedding_model.encode_texts([])

    def test_encode_texts_rejects_empty_string(self):
        with self.assertRaises(ValueError):
            self.embedding_model.encode_texts([""])

    def test_similarity_returns_float(self):
        self.mock_model.encode.return_value = np.array([
            [1.0, 0.0],
            [1.0, 0.0]
        ])

        score = self.embedding_model.similarity(
            "Python developer",
            "Backend engineer"
        )

        self.assertIsInstance(score, float)
        self.assertAlmostEqual(score, 1.0)

    def test_similarity_returns_zero_for_orthogonal_vectors(self):
        self.mock_model.encode.return_value = np.array([
            [1.0, 0.0],
            [0.0, 1.0]
        ])

        score = self.embedding_model.similarity(
            "Python developer",
            "Graphic designer"
        )

        self.assertAlmostEqual(score, 0.0)


if __name__ == "__main__":
    unittest.main()