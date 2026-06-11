"""Data loading and processing utilities."""
import os
from pathlib import Path
from typing import List, Optional
import json
import pandas as pd
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain_community.document_loaders import (
    TextLoader,
    JSONLoader,
    CSVLoader,
)

try:
    from langchain_community.document_loaders import PyPDFLoader
    PDF_AVAILABLE = True
except ImportError:
    PDF_AVAILABLE = False

from src.config import CHUNK_SIZE, CHUNK_OVERLAP


class DataLoader:
    """Load and process documents from various formats."""

    def __init__(self, chunk_size: int = CHUNK_SIZE, chunk_overlap: int = CHUNK_OVERLAP):
        self.chunk_size = chunk_size
        self.chunk_overlap = chunk_overlap
        self.text_splitter = RecursiveCharacterTextSplitter(
            chunk_size=chunk_size,
            chunk_overlap=chunk_overlap,
            separators=["\n\n", "\n", " ", ""],
        )

    def load_text_file(self, file_path: str) -> List[dict]:
        """Load and chunk a text file."""
        loader = TextLoader(file_path)
        documents = loader.load()
        chunks = self.text_splitter.split_documents(documents)
        return [{"text": chunk.page_content, "source": file_path} for chunk in chunks]

    def load_pdf_file(self, file_path: str) -> List[dict]:
        """Load and chunk a PDF file."""
        if not PDF_AVAILABLE:
            raise ImportError("PyPDF is required for PDF loading. Install with: pip install pypdf")
        loader = PyPDFLoader(file_path)
        documents = loader.load()
        chunks = self.text_splitter.split_documents(documents)
        return [
            {
                "text": chunk.page_content,
                "source": file_path,
                "page": chunk.metadata.get("page", 0),
            }
            for chunk in chunks
        ]

    def load_json_file(self, file_path: str, jq_schema: Optional[str] = None) -> List[dict]:
        """Load JSON file (supports nested structures)."""
        with open(file_path, "r") as f:
            data = json.load(f)

        if isinstance(data, list):
            documents = [{"text": str(item), "source": file_path} for item in data]
        elif isinstance(data, dict):
            documents = [{"text": str(v), "source": file_path, "key": k} for k, v in data.items()]
        else:
            documents = [{"text": str(data), "source": file_path}]

        chunks = self.text_splitter.split_documents(
            [type("Doc", (), {"page_content": d["text"], "metadata": d})() for d in documents]
        )
        return [
            {"text": chunk.page_content, "source": file_path} for chunk in chunks
        ]

    def load_csv_file(self, file_path: str, text_columns: Optional[List[str]] = None) -> List[dict]:
        """Load CSV file."""
        df = pd.read_csv(file_path)
        if text_columns is None:
            text_columns = df.columns.tolist()

        documents = []
        for idx, row in df.iterrows():
            text = " ".join([f"{col}: {row[col]}" for col in text_columns if col in row])
            documents.append({"text": text, "source": file_path, "row": idx})

        chunks = self.text_splitter.split_documents(
            [type("Doc", (), {"page_content": d["text"], "metadata": d})() for d in documents]
        )
        return [
            {"text": chunk.page_content, "source": file_path} for chunk in chunks
        ]

    def load_file(self, file_path: str) -> List[dict]:
        """Load a file based on its extension."""
        file_path = str(file_path)
        ext = Path(file_path).suffix.lower()

        if ext == ".txt":
            return self.load_text_file(file_path)
        elif ext == ".pdf" and PDF_AVAILABLE:
            return self.load_pdf_file(file_path)
        elif ext == ".json":
            return self.load_json_file(file_path)
        elif ext == ".csv":
            return self.load_csv_file(file_path)
        else:
            raise ValueError(f"Unsupported file format: {ext}")

    def load_directory(self, directory_path: str) -> List[dict]:
        """Load all supported files from a directory."""
        all_documents = []
        directory = Path(directory_path)

        supported_extensions = {".txt", ".json", ".csv"}
        if PDF_AVAILABLE:
            supported_extensions.add(".pdf")

        for file_path in directory.rglob("*"):
            if file_path.suffix.lower() in supported_extensions:
                try:
                    docs = self.load_file(file_path)
                    all_documents.extend(docs)
                except Exception as e:
                    print(f"Error loading {file_path}: {e}")

        return all_documents
