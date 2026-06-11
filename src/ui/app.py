"""Streamlit web interface for AI Q&A System."""
import streamlit as st
from pathlib import Path
import os
import sys

# Add parent directory to path
sys.path.insert(0, str(Path(__file__).parent.parent.parent))

from src.data.loaders import DataLoader
from src.utils.retrieval import RAGPipeline
from src.models.llm import OllamaLLM
from src.config import UPLOADS_DIR, APP_NAME

# Page configuration
st.set_page_config(
    page_title=APP_NAME,
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded",
)

# Custom styling
st.markdown(
    """
    <style>
    .main-header {
        text-align: center;
        margin-bottom: 30px;
    }
    .stats-container {
        display: flex;
        justify-content: space-around;
        gap: 20px;
        margin: 20px 0;
    }
    .stat-card {
        flex: 1;
        padding: 20px;
        background-color: #f0f2f6;
        border-radius: 10px;
        text-align: center;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

# Initialize session state
if "rag_pipeline" not in st.session_state:
    st.session_state.rag_pipeline = RAGPipeline()

if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

if "documents_loaded" not in st.session_state:
    st.session_state.documents_loaded = False


def load_documents_from_files(uploaded_files):
    """Load documents from uploaded files."""
    loader = DataLoader()
    all_documents = []

    with st.spinner("📂 Processing files..."):
        for uploaded_file in uploaded_files:
            try:
                # Save uploaded file temporarily
                file_path = UPLOADS_DIR / uploaded_file.name
                with open(file_path, "wb") as f:
                    f.write(uploaded_file.getbuffer())

                # Load documents
                documents = loader.load_file(str(file_path))
                all_documents.extend(documents)
                st.success(f"✓ Loaded: {uploaded_file.name} ({len(documents)} chunks)")

            except Exception as e:
                st.error(f"✗ Error loading {uploaded_file.name}: {str(e)}")

    if all_documents:
        with st.spinner("🔄 Adding to knowledge base..."):
            success = st.session_state.rag_pipeline.add_documents(all_documents)
            if success:
                st.session_state.documents_loaded = True
                st.success(f"✓ Total documents loaded: {len(all_documents)}")
                return True
    return False


def display_stats():
    """Display system statistics."""
    stats = st.session_state.rag_pipeline.get_stats()

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric("📚 Documents", stats["documents_in_db"])

    with col2:
        status = "🟢 Online" if stats["llm_available"] else "🔴 Offline"
        st.metric("LLM Status", status)

    with col3:
        st.metric("🤖 Model", stats["current_model"])

    with col4:
        st.metric("🔝 Top K", stats["top_k"])


def main():
    """Main application."""
    # Header
    st.title(f"🤖 {APP_NAME}")
    st.markdown("Answer questions based on your custom dataset using local AI")

    # Sidebar
    with st.sidebar:
        st.header("⚙️ Configuration")

        # File upload
        st.subheader("📤 Upload Dataset")
        uploaded_files = st.file_uploader(
            "Choose files (TXT, PDF, JSON, CSV)",
            accept_multiple_files=True,
            type=["txt", "pdf", "json", "csv"],
        )

        if uploaded_files:
            if st.button("🚀 Load Documents", use_container_width=True):
                load_documents_from_files(uploaded_files)

        # Clear knowledge base
        st.subheader("🗑️ Management")
        if st.button("Clear Knowledge Base", use_container_width=True):
            with st.spinner("Clearing..."):
                st.session_state.rag_pipeline.clear_knowledge_base()
                st.session_state.documents_loaded = False
                st.success("Knowledge base cleared!")

        # Settings
        st.subheader("⚙️ Parameters")
        top_k = st.slider("Top K Results", 1, 10, 3)
        similarity_threshold = st.slider("Similarity Threshold", 0.0, 1.0, 0.5, 0.05)

        # Update settings
        st.session_state.rag_pipeline.top_k = top_k
        st.session_state.rag_pipeline.similarity_threshold = similarity_threshold

        # System info
        st.divider()
        st.subheader("ℹ️ System Info")
        display_stats()

        # Help
        st.divider()
        st.subheader("📖 Help")
        st.markdown(
            """
            1. **Upload Dataset**: Add your data files (TXT, PDF, JSON, CSV)
            2. **Ask Questions**: Type your question in the chat
            3. **Get Answers**: AI retrieves relevant info and generates answers
            4. **Adjust Settings**: Fine-tune retrieval and parameters

            **Requirements:**
            - Ollama running: `ollama serve`
            - Model downloaded: `ollama pull mistral`
            """
        )

    # Main content
    if not st.session_state.documents_loaded:
        st.info("👈 Upload documents from the sidebar to get started!")
    else:
        st.success(f"✓ Knowledge base ready! ({st.session_state.rag_pipeline.get_stats()['documents_in_db']} documents)")

    # Chat interface
    st.divider()
    st.subheader("💬 Ask Questions")

    # Chat history
    for idx, message in enumerate(st.session_state.chat_history):
        with st.chat_message(message["role"]):
            if message["role"] == "user":
                st.write(message["content"])
            else:
                st.write(message["content"])
                if "sources" in message:
                    with st.expander("📖 View Sources"):
                        for source in message["sources"]:
                            st.markdown(f"**Relevance:** {source['similarity']:.2%}")
                            st.text(source["text"])
                            st.divider()

    # Input area
    if prompt := st.chat_input("Ask a question about your dataset..."):
        if not st.session_state.documents_loaded:
            st.error("⚠️ Please load documents first!")
        else:
            # Add user message to history
            st.session_state.chat_history.append({"role": "user", "content": prompt})

            with st.chat_message("user"):
                st.write(prompt)

            # Generate answer
            with st.spinner("🔄 Thinking..."):
                try:
                    result = st.session_state.rag_pipeline.answer(prompt)
                    answer = result["answer"]
                    sources = result["sources"]
                    confidence = result["confidence"]

                    # Add assistant message to history
                    st.session_state.chat_history.append({
                        "role": "assistant",
                        "content": answer,
                        "sources": sources,
                        "confidence": confidence,
                    })

                    # Display answer
                    with st.chat_message("assistant"):
                        st.write(answer)
                        col1, col2 = st.columns(2)
                        with col1:
                            st.metric("🎯 Confidence", f"{confidence:.2%}")
                        with col2:
                            st.metric("📊 Sources", len(sources))

                        if sources:
                            with st.expander("📖 View Sources"):
                                for idx, source in enumerate(sources, 1):
                                    st.markdown(f"**Source {idx}** - Relevance: {source['similarity']:.2%}")
                                    st.text(source["text"])
                                    st.divider()

                except Exception as e:
                    st.error(f"❌ Error: {str(e)}")
                    st.info("💡 Make sure Ollama is running: `ollama serve`")


if __name__ == "__main__":
    main()
