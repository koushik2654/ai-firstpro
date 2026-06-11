"""Tests for embeddings module."""
import pytest
from src.models.embeddings import EmbeddingGenerator


@pytest.fixture
def embedding_gen():
    return EmbeddingGenerator()


def test_embed_single_text(embedding_gen):
    """Test embedding a single text."""
    text = "This is a test document."
    embedding = embedding_gen.embed(text)
    assert embedding is not None
    assert len(embedding) == embedding_gen.get_embedding_dimension()


def test_embed_batch(embedding_gen):
    """Test embedding multiple texts."""
    texts = ["Document 1", "Document 2", "Document 3"]
    embeddings = embedding_gen.embed_batch(texts)
    assert len(embeddings) == len(texts)


def test_similarity(embedding_gen):
    """Test similarity calculation."""
    text1 = "The cat is on the mat"
    text2 = "The cat is on the mat"
    text3 = "The dog is in the house"

    sim_identical = embedding_gen.similarity(text1, text2)
    sim_different = embedding_gen.similarity(text1, text3)

    assert sim_identical > sim_different
    assert 0 <= sim_identical <= 1
    assert 0 <= sim_different <= 1


def test_embedding_dimension(embedding_gen):
    """Test embedding dimension."""
    dim = embedding_gen.get_embedding_dimension()
    assert dim > 0
    assert isinstance(dim, int)
