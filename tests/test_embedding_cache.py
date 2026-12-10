from unittest import TestCase
from unittest.mock import patch

from app.embeddings import get_embedding_model


class TestEmbeddingModelCache(TestCase):

    def setUp(self):
        get_embedding_model.cache_clear()

    def tearDown(self):
        get_embedding_model.cache_clear()

    @patch("app.embeddings.SemanticEmbeddingModel")
    def test_model_is_created_only_once(self, mock_model_class):

        mock_instance = mock_model_class.return_value

        first_model = get_embedding_model()
        second_model = get_embedding_model()

        self.assertIs(first_model, second_model)
        mock_model_class.assert_called_once_with(
            "sentence-transformers/all-MiniLM-L6-v2"
        )