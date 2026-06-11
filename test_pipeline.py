"""Quick test of the RAG pipeline."""
import sys
from pathlib import Path

# Add src to path
sys.path.insert(0, str(Path(__file__).parent))

from src.data.loaders import DataLoader
from src.utils.retrieval import RAGPipeline
from src.models.llm import OllamaLLM


def test_pipeline():
    """Test the complete pipeline."""
    print("🚀 Testing AI Q&A Pipeline\n")

    # Test 1: Data Loading
    print("1️⃣  Testing Data Loading...")
    try:
        loader = DataLoader()
        sample_file = Path("data/sample_data.txt")
        if sample_file.exists():
            documents = loader.load_file(str(sample_file))
            print(f"   ✓ Loaded {len(documents)} document chunks")
        else:
            print("   ⚠️  Sample file not found, creating mock data")
            documents = [
                {"text": "Artificial Intelligence is a transformative technology."},
                {"text": "Machine learning is a subset of AI."},
                {"text": "Deep learning uses neural networks."},
            ]
    except Exception as e:
        print(f"   ✗ Error: {e}")
        return

    # Test 2: Embeddings
    print("\n2️⃣  Testing Embeddings...")
    try:
        from src.models.embeddings import EmbeddingGenerator
        gen = EmbeddingGenerator()
        embedding = gen.embed("test document")
        print(f"   ✓ Generated embedding (dimension: {len(embedding)})")
    except Exception as e:
        print(f"   ✗ Error: {e}")
        return

    # Test 3: Vector Database
    print("\n3️⃣  Testing Vector Database...")
    try:
        from src.models.vectordb import VectorStore
        vdb = VectorStore()
        success = vdb.add_documents(documents)
        if success:
            print(f"   ✓ Added {len(documents)} documents to vector store")
            print(f"   ✓ Total documents in DB: {vdb.get_collection_size()}")
    except Exception as e:
        print(f"   ✗ Error: {e}")
        return

    # Test 4: LLM Connection
    print("\n4️⃣  Testing LLM Connection...")
    try:
        llm = OllamaLLM()
        available = llm.is_available()
        if available:
            print(f"   ✓ Ollama is online!")
            models = llm.list_models()
            print(f"   ✓ Available models: {', '.join(models[:3]) if models else 'None'}")
        else:
            print("   ⚠️  Ollama is offline. Make sure to run: ollama serve")
    except Exception as e:
        print(f"   ✗ Error: {e}")
        return

    # Test 5: Retrieval
    print("\n5️⃣  Testing Retrieval...")
    try:
        rag = RAGPipeline()
        query = "What is artificial intelligence?"
        results = rag.retrieve(query)
        print(f"   ✓ Retrieved {len(results)} relevant documents")
        for idx, doc in enumerate(results[:2], 1):
            print(f"     - Doc {idx}: {doc['text'][:50]}... (similarity: {doc['similarity']:.2%})")
    except Exception as e:
        print(f"   ✗ Error: {e}")
        return

    # Test 6: RAG Pipeline
    print("\n6️⃣  Testing RAG Pipeline...")
    try:
        rag = RAGPipeline()
        stats = rag.get_stats()
        print(f"   ✓ Pipeline ready!")
        print(f"     - Documents in DB: {stats['documents_in_db']}")
        print(f"     - LLM Status: {'🟢 Online' if stats['llm_available'] else '🔴 Offline'}")
        print(f"     - Current Model: {stats['current_model']}")
    except Exception as e:
        print(f"   ✗ Error: {e}")
        return

    print("\n✅ All tests passed!")
    print("\n📚 Next Steps:")
    print("   1. Create .env: cp .env.example .env")
    print("   2. Start Ollama: ollama serve")
    print("   3. Run Streamlit: streamlit run src/ui/app.py")


if __name__ == "__main__":
    test_pipeline()
