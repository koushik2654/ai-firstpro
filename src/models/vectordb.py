"""Vector database management using ChromaDB."""
from typing import List, Dict, Optional
import chromadb
from src.config import PERSIST_DIRECTORY, COLLECTION_NAME
from src.models.embeddings import EmbeddingGenerator


class VectorStore:
    """Manage document storage and retrieval with ChromaDB."""

    def __init__(
        self,
        persist_directory: str = PERSIST_DIRECTORY,
        collection_name: str = COLLECTION_NAME,
    ):
        self.persist_directory = persist_directory
        self.collection_name = collection_name
        self.embedding_gen = EmbeddingGenerator()

        # Initialize ChromaDB client (new API)
        self.client = chromadb.PersistentClient(path=persist_directory)
        self.collection = self.client.get_or_create_collection(
            name=collection_name,
            metadata={"hnsw:space": "cosine"}
        )

    def add_documents(self, documents: List[Dict]) -> bool:
        """Add documents to the vector store."""
        if not documents:
            return False

        ids = []
        metadatas = []
        documents_text = []

        for idx, doc in enumerate(documents):
            doc_id = f"doc_{idx}_{hash(doc['text']) % 10000}"
            ids.append(doc_id)
            documents_text.append(doc["text"])

            metadata = {k: str(v) for k, v in doc.items() if k != "text"}
            metadatas.append(metadata)

        # Generate embeddings
        embeddings = self.embedding_gen.embed_batch(documents_text)

        # Add to collection
        self.collection.add(
            ids=ids,
            embeddings=embeddings,
            documents=documents_text,
            metadatas=metadatas,
        )

        return True

    def search(self, query: str, top_k: int = 3) -> List[Dict]:
        """Search for similar documents."""
        query_embedding = self.embedding_gen.embed(query)

        results = self.collection.query(
            query_embeddings=[query_embedding],
            n_results=top_k,
        )

        retrieved_docs = []
        if results and results["documents"]:
            for doc, distance, metadata in zip(
                results["documents"][0],
                results["distances"][0],
                results["metadatas"][0],
            ):
                retrieved_docs.append({
                    "text": doc,
                    "similarity": 1 - distance,  # Convert distance to similarity
                    "metadata": metadata,
                })

        return retrieved_docs

    def clear_collection(self) -> bool:
        """Clear all documents from collection."""
        try:
            self.client.delete_collection(name=self.collection_name)
            self.collection = self.client.get_or_create_collection(
                name=self.collection_name,
                metadata={"hnsw:space": "cosine"}
            )
            return True
        except Exception as e:
            print(f"Error clearing collection: {e}")
            return False

    def get_collection_size(self) -> int:
        """Get number of documents in collection."""
        return self.collection.count()

    def persist(self) -> None:
        """Persist the collection to disk."""
        self.client.persist()
