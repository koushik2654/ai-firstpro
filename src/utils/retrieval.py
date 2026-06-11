"""Retrieval-Augmented Generation (RAG) pipeline."""
from typing import List, Dict, Optional
from src.models.vectordb import VectorStore
from src.models.llm import OllamaLLM
from src.config import TOP_K_RESULTS, SIMILARITY_THRESHOLD


class RAGPipeline:
    """Retrieval-Augmented Generation pipeline."""

    def __init__(
        self,
        vector_store: Optional[VectorStore] = None,
        llm: Optional[OllamaLLM] = None,
        top_k: int = TOP_K_RESULTS,
        similarity_threshold: float = SIMILARITY_THRESHOLD,
    ):
        self.vector_store = vector_store or VectorStore()
        self.llm = llm or OllamaLLM()
        self.top_k = top_k
        self.similarity_threshold = similarity_threshold

    def retrieve(self, query: str) -> List[Dict]:
        """Retrieve relevant documents."""
        results = self.vector_store.search(query, top_k=self.top_k)
        # Filter by similarity threshold
        return [r for r in results if r["similarity"] >= self.similarity_threshold]

    def format_context(self, documents: List[Dict]) -> str:
        """Format retrieved documents as context."""
        context_parts = []
        for idx, doc in enumerate(documents, 1):
            similarity = doc.get("similarity", 0)
            context_parts.append(
                f"[Document {idx} - Relevance: {similarity:.2%}]\n{doc['text']}"
            )
        return "\n\n".join(context_parts)

    def generate_answer(self, query: str, context: str) -> str:
        """Generate answer using LLM with context."""
        prompt = f"""Based on the provided context, answer the following question. 
If the answer is not in the context, say "I don't have enough information to answer this question."

Context:
{context}

Question: {query}

Answer:"""

        return self.llm.generate(prompt).strip()

    def answer(self, query: str) -> Dict:
        """End-to-end RAG: retrieve and generate answer."""
        # Retrieve relevant documents
        retrieved_docs = self.retrieve(query)

        if not retrieved_docs:
            return {
                "query": query,
                "answer": "I couldn't find relevant information to answer your question. Please try asking about topics covered in your dataset.",
                "sources": [],
                "confidence": 0.0,
            }

        # Format context
        context = self.format_context(retrieved_docs)

        # Generate answer
        answer = self.generate_answer(query, context)

        # Calculate average similarity as confidence
        avg_similarity = sum(d["similarity"] for d in retrieved_docs) / len(retrieved_docs)

        return {
            "query": query,
            "answer": answer,
            "sources": [
                {
                    "text": d["text"][:100] + "...",
                    "similarity": d["similarity"],
                    "metadata": d["metadata"],
                }
                for d in retrieved_docs
            ],
            "confidence": avg_similarity,
        }

    def add_documents(self, documents: List[Dict]) -> bool:
        """Add documents to the knowledge base."""
        return self.vector_store.add_documents(documents)

    def clear_knowledge_base(self) -> bool:
        """Clear all documents."""
        return self.vector_store.clear_collection()

    def get_stats(self) -> Dict:
        """Get pipeline statistics."""
        return {
            "documents_in_db": self.vector_store.get_collection_size(),
            "llm_available": self.llm.is_available(),
            "current_model": self.llm.model,
            "top_k": self.top_k,
            "similarity_threshold": self.similarity_threshold,
        }
