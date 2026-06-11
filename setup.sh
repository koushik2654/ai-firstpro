#!/bin/bash
set -e

echo "🚀 Setting up AI Q&A System..."
echo ""

# Check if virtual environment exists
if [ ! -d "venv" ]; then
    echo "📦 Creating virtual environment..."
    python3 -m venv venv
fi

# Activate virtual environment
echo "🔧 Activating virtual environment..."
source venv/bin/activate

# Install dependencies
echo "📚 Installing dependencies..."
pip install -r requirements.txt -q

echo ""
echo "✅ Setup complete!"
echo ""
echo "📋 Next steps:"
echo "1. Create .env file: cp .env.example .env"
echo "2. Start Ollama: ollama serve"
echo "3. Pull a model: ollama pull mistral"
echo "4. Run the app: streamlit run src/ui/app.py"
echo ""
echo "🌐 The app will open at: http://localhost:8501"
