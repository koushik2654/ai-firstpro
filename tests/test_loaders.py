"""Tests for data loaders."""
import pytest
from pathlib import Path
import tempfile
import json
from src.data.loaders import DataLoader


@pytest.fixture
def data_loader():
    return DataLoader()


@pytest.fixture
def sample_text_file():
    """Create a sample text file."""
    with tempfile.NamedTemporaryFile(mode="w", suffix=".txt", delete=False) as f:
        f.write("This is a sample document.\n" * 10)
        return f.name


@pytest.fixture
def sample_json_file():
    """Create a sample JSON file."""
    with tempfile.NamedTemporaryFile(mode="w", suffix=".json", delete=False) as f:
        json.dump({"key1": "value1", "key2": "value2"}, f)
        return f.name


def test_load_text_file(data_loader, sample_text_file):
    """Test loading a text file."""
    documents = data_loader.load_text_file(sample_text_file)
    assert len(documents) > 0
    assert "text" in documents[0]
    assert "source" in documents[0]


def test_load_json_file(data_loader, sample_json_file):
    """Test loading a JSON file."""
    documents = data_loader.load_json_file(sample_json_file)
    assert len(documents) > 0
    assert "text" in documents[0]


def test_load_file_routing(data_loader, sample_text_file):
    """Test file routing."""
    documents = data_loader.load_file(sample_text_file)
    assert len(documents) > 0
    assert isinstance(documents, list)


def test_text_splitting(data_loader, sample_text_file):
    """Test that text is properly split."""
    documents = data_loader.load_text_file(sample_text_file)
    for doc in documents:
        assert len(doc["text"]) <= data_loader.chunk_size + 100  # Allow some margin
