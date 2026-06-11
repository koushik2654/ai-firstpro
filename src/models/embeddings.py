"""Embedding generation module."""
from typing import List, Optional
from sentence_transformers import SentenceTransformer
import numpy as np
from src.config import EMBEDDING_MODEL


class EmbeddingGenerator:
    """Generate embeddings for text documents."""

    def __init__(self, model_name: str = EMBEDDING_MODEL):
        self.model_name = model_name
        self.model = SentenceTransformer(model_name)

    def embed(self, text: str) -> np.ndarray:
        """Generate embedding for a single text."""
        return self.model.encode(text, convert_to_numpy=True)

    def embed_batch(self, texts: List[str], batch_size: int = 32) -> List[np.ndarray]:
        """Generate embeddings for multiple texts."""
        embeddings = self.model.encode(texts, batch_size=batch_size, convert_to_numpy=True)
        return embeddings.tolist() if isinstance(embeddings, np.ndarray) else embeddings

    def similarity(self, text1: str, text2: str) -> float:
        """Calculate similarity between two texts."""
        embedding1 = self.embed(text1)
        embedding2 = self.embed(text2)
        return float(np.dot(embedding1, embedding2) / (np.linalg.norm(embedding1) * np.linalg.norm(embedding2)))

    def get_embedding_dimension(self) -> int:
        """Get dimension of embeddings."""
        return self.model.get_sentence_embedding_dimension()
