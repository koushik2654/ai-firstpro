# AI Q&A System - Custom Dataset LLM

A Retrieval-Augmented Generation (RAG) system that answers questions based on your custom dataset using local LLMs.

## Features
- 📚 Load and process custom datasets (PDF, TXT, JSON, CSV)
- 🔍 Fast similarity search with vector embeddings
- 🤖 Local LLM integration (LLaMA, Mistral via Ollama)
- 🌐 User-friendly Streamlit web interface
- ⚡ Efficient vector database (ChromaDB)

## Tech Stack
- **Frontend**: Streamlit
- **Backend**: Python, LangChain
- **LLM**: Ollama (Local Models: LLaMA, Mistral)
- **Vector DB**: ChromaDB
- **Embeddings**: Sentence Transformers

## Prerequisites
- Python 3.9+
- Ollama (download from https://ollama.ai)

## Installation

### 1. Clone the repository
```bash
git clone <repo-url>
cd ai-qa-system
```

### 2. Create virtual environment
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Set up environment variables
```bash
cp .env.example .env
# Edit .env with your configuration
```

### 5. Set up Ollama
```bash
# Download and install Ollama from https://ollama.ai
# Then pull a model
ollama pull mistral
# or
ollama pull llama2
```

## Usage

### Start Ollama server
```bash
ollama serve
```

### Run the application
```bash
streamlit run src/ui/app.py
```

The app will open in your browser at `http://localhost:8501`

## Project Structure
```
.
├── src/
│   ├── data/              # Data loading and processing
│   ├── models/            # LLM and embedding models
│   ├── utils/             # Utility functions
│   └── ui/                # Streamlit interface
├── data/
│   └── uploads/           # User uploaded datasets
├── tests/                 # Unit tests
├── requirements.txt       # Python dependencies
├── .env.example          # Environment template
└── README.md             # This file
```

## Workflow

1. **Upload Dataset**: Add your custom dataset (PDF, TXT, JSON, CSV)
2. **Processing**: System converts documents to embeddings
3. **Storage**: Embeddings stored in ChromaDB
4. **Query**: Ask questions in natural language
5. **Retrieval**: System finds relevant data chunks
6. **Generation**: LLM generates answer using context

## Configuration

Edit `.env` to customize:
- `OLLAMA_MODEL`: Change to `llama2`, `neural-chat`, etc.
- `OLLAMA_BASE_URL`: Point to Ollama server location
- `DEBUG`: Enable/disable debug mode

## Available Models (via Ollama)
- `mistral` - Fast, efficient 7B model
- `llama2` - Meta's LLaMA 2 model
- `neural-chat` - Intel's optimized chat model
- `orca-mini` - Lightweight option
- And many more: `ollama pull <model-name>`

## Development

### Run tests
```bash
pytest tests/
```

### Code formatting
```bash
black src/
```

### Linting
```bash
flake8 src/
```

## Troubleshooting

### Ollama Connection Error
- Ensure Ollama is running: `ollama serve`
- Check `OLLAMA_BASE_URL` in `.env`

### Out of Memory
- Use smaller model: `mistral` or `orca-mini`
- Reduce chunk size in configuration

### Slow Responses
- Ensure sufficient RAM (8GB+ recommended)
- Use GPU-enabled Ollama setup

## Next Steps
1. Upload your dataset in the web interface
2. Configure embedding and retrieval settings
3. Start asking questions!

## License
MIT

## Support
For issues, questions, or suggestions, please open an issue on GitHub.
