from sentence_transformers import SentenceTransformer
import numpy as np


class SemanticEmbeddingModel:
    """
    Converts text into semantic embedding vectors
    and calculates similarity between text inputs.
    """

    def __init__(
        self,
        model_name="sentence-transformers/all-MiniLM-L6-v2"
    ):
        self.model = SentenceTransformer(model_name)

    def encode_texts(self, texts):
        """
        Convert a list of texts into normalized embeddings.
        """

        if not texts:
            raise ValueError("Texts cannot be empty")

        if any(not text.strip() for text in texts):
            raise ValueError("Texts cannot contain empty strings")

        embeddings = self.model.encode(
            texts,
            normalize_embeddings=True
        )

        return np.asarray(embeddings)

    def similarity(self, text1, text2):
        """
        Calculate cosine similarity between two texts.
        """

        embeddings = self.encode_texts([text1, text2])

        similarity_score = np.dot(
            embeddings[0],
            embeddings[1]
        )

        return float(similarity_score)