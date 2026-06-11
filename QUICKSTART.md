# 🚀 Quick Start Guide - AI Q&A System

## Overview
Your AI Q&A system is fully configured and ready to use! This guide will get you up and running in minutes.

## Prerequisites
- **Ollama** (for local LLM) - Download from https://ollama.ai
- **Python 3.9+** (already installed)
- **Virtual environment** (already created)

## Step 1: Download & Setup Ollama

### macOS/Linux
```bash
# Download and install Ollama from https://ollama.ai
# Then run:
ollama serve
```

### Windows
Download from https://ollama.ai and follow the installer

## Step 2: Pull a Language Model

In a new terminal:
```bash
ollama pull mistral
# or try these alternatives:
ollama pull llama2
ollama pull neural-chat
ollama pull orca-mini  # lightweight option
```

Check available models:
```bash
ollama list
```

## Step 3: Configure Environment

```bash
# Copy environment template
cp .env.example .env

# Optional: Edit .env to change settings
# - OLLAMA_MODEL: Change to llama2, neural-chat, etc.
# - OLLAMA_BASE_URL: Point to Ollama server
# - DEBUG: Enable debug mode
```

## Step 4: Run the Application

```bash
# Activate virtual environment (if not already active)
source venv/bin/activate

# Run Streamlit
streamlit run src/ui/app.py
```

The app will open at: **http://localhost:8501**

## Usage Workflow

### 1. Upload Your Data
- Click "📤 Upload Dataset" in the sidebar
- Select files: TXT, PDF, JSON, or CSV
- Click "🚀 Load Documents"
- Wait for processing to complete

### 2. Ask Questions
- Type your question in the chat input
- System retrieves relevant data and generates an answer
- View sources and confidence score

### 3. Adjust Settings
- **Top K Results**: Number of documents to retrieve (1-10)
- **Similarity Threshold**: Minimum relevance (0.0-1.0)
- Affects answer quality and speed

### 4. Manage Knowledge Base
- **Clear Knowledge Base**: Remove all documents and start fresh
- Useful for switching to different datasets

## Supported File Formats

| Format | Extension | Use Case |
|--------|-----------|----------|
| Text | `.txt` | Documents, articles, notes |
| PDF | `.pdf` | Papers, books, reports |
| JSON | `.json` | Structured data |
| CSV | `.csv` | Tabular data, spreadsheets |

## Example Workflows

### Workflow 1: Knowledge Base from Documents
```
1. Save your PDFs to data/uploads/
2. Upload via UI or load directory
3. Ask questions about content
```

### Workflow 2: FAQ Assistant
```
1. Create FAQ.csv with Q&A pairs
2. Upload CSV file
3. Users get instant answers
```

### Workflow 3: Research Assistant
```
1. Download research papers as PDFs
2. Upload all papers
3. Ask cross-paper questions
```

## Troubleshooting

### ❌ "Ollama is offline"
**Solution:**
```bash
# Make sure Ollama is running in another terminal
ollama serve

# Check connection
curl http://localhost:11434/api/tags
```

### ❌ "No documents loaded"
**Solution:**
- Ensure files are in supported format (.txt, .pdf, .json, .csv)
- Check file size (very large files may need chunking)
- Try with sample data first: data/sample_data.txt

### ❌ "Out of Memory"
**Solution:**
- Use smaller model: `ollama pull orca-mini`
- Reduce chunk size in src/config.py
- Close other applications

### ❌ "Slow responses"
**Solution:**
- Ensure sufficient RAM (8GB+ recommended)
- Use GPU-enabled Ollama setup
- Reduce top_k results

## Testing the System

```bash
# Test pipeline without Streamlit
source venv/bin/activate
python test_pipeline.py
```

## Project Structure

```
.
├── src/
│   ├── data/
│   │   └── loaders.py          # Data loading utilities
│   ├── models/
│   │   ├── embeddings.py       # Text embeddings
│   │   ├── vectordb.py         # Vector database
│   │   └── llm.py              # LLM integration
│   ├── utils/
│   │   └── retrieval.py        # RAG pipeline
│   ├── ui/
│   │   └── app.py              # Streamlit interface
│   └── config.py               # Configuration
├── data/
│   ├── uploads/                # Uploaded files
│   ├── chroma_db/              # Vector database
│   └── sample_data.txt         # Example dataset
├── tests/
│   ├── test_loaders.py         # Data loader tests
│   └── test_embeddings.py      # Embedding tests
└── requirements.txt            # Dependencies
```

## Advanced Configuration

### Changing the LLM Model

Edit `.env`:
```
OLLAMA_MODEL=llama2
```

Or in config.py:
```python
OLLAMA_MODEL = "neural-chat"  # Fast chat model
OLLAMA_MODEL = "orca-mini"    # Lightweight
OLLAMA_MODEL = "dolphin-mixtral"  # High quality
```

### Fine-tuning Retrieval

In src/config.py:
```python
# Increase for more context, decrease for faster responses
CHUNK_SIZE = 500
CHUNK_OVERLAP = 50

# Higher = more documents retrieved
TOP_K_RESULTS = 3

# Higher = only highly relevant documents
SIMILARITY_THRESHOLD = 0.5

# Temperature affects answer creativity
LLM_TEMPERATURE = 0.7
```

### Adding Custom Embeddings Model

Edit src/config.py:
```python
EMBEDDING_MODEL = "sentence-transformers/all-mpnet-base-v2"  # Higher quality
# or
EMBEDDING_MODEL = "sentence-transformers/all-MiniLM-L6-v2"  # Faster
```

## Performance Tips

1. **Start Small**: Test with a few documents first
2. **Use Right Model**: Balance speed vs quality
   - Fast: orca-mini, neural-chat
   - Balanced: mistral
   - Quality: llama2, dolphin-mixtral
3. **Optimize Chunk Size**: Too small = slow, too large = lose context
4. **Monitor Resources**: Watch CPU/Memory in Activity Monitor

## Running on GPU (Advanced)

For faster inference, configure Ollama to use GPU:
```bash
# Update Ollama settings for GPU acceleration
# See: https://github.com/ollama/ollama#gpu-support
```

## Next Steps

1. ✅ Start Ollama and pull a model
2. ✅ Run `streamlit run src/ui/app.py`
3. ✅ Upload your first dataset
4. ✅ Ask questions!

## Support

- 📖 Full docs: See README.md
- 🐛 Issues: Check troubleshooting section
- 💬 Questions: Refer to configuration section

---

**Enjoy building with local AI! 🚀**
