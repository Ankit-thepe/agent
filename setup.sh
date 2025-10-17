#!/bin/bash
# setup.sh - Quick Setup Script for YouTube Intelligence Agent
# Team: NeuralHackers

echo "🚀 Setting up YouTube Intelligence Agent - NeuralHackers"
echo "=================================================="

# Check Python version
echo "📋 Checking Python installation..."
python_version=$(python3 --version 2>&1)
if [[ $? -eq 0 ]]; then
    echo "✅ Python found: $python_version"
else
    echo "❌ Python 3 is required. Please install Python 3.8+ and try again."
    exit 1
fi

# Check pip
echo "📦 Checking pip installation..."
if command -v pip3 &> /dev/null; then
    echo "✅ pip found"
else
    echo "❌ pip is required. Please install pip and try again."
    exit 1
fi

# Create virtual environment
echo "🏗️  Creating virtual environment..."
if [ ! -d "venv" ]; then
    python3 -m venv venv
    echo "✅ Virtual environment created"
else
    echo "✅ Virtual environment already exists"
fi

# Activate virtual environment
echo "🔄 Activating virtual environment..."
source venv/bin/activate

# Upgrade pip
echo "⬆️  Upgrading pip..."
pip install --upgrade pip

# Install requirements
echo "📚 Installing dependencies..."
pip install -r requirements.txt

if [[ $? -eq 0 ]]; then
    echo "✅ Dependencies installed successfully"
else
    echo "❌ Failed to install dependencies. Please check requirements.txt"
    exit 1
fi

# Setup environment file
echo "⚙️  Setting up environment configuration..."
if [ ! -f ".env" ]; then
    cp .env.example .env
    echo "✅ Environment file created (.env)"
    echo "📝 Please edit .env file with your API keys"
else
    echo "✅ Environment file already exists"
fi

# Create output directories
echo "📁 Creating output directories..."
mkdir -p demo_outputs
mkdir -p logs
mkdir -p temp
echo "✅ Directories created"

# Test installation
echo "🧪 Testing installation..."
python -c "import composio, groq, yt_dlp; print('✅ Core modules imported successfully')"

if [[ $? -eq 0 ]]; then
    echo ""
    echo "🎉 Setup completed successfully!"
    echo ""
    echo "📋 Next steps:"
    echo "1. Edit .env file with your API keys:"
    echo "   - COMPOSIO_API_KEY (required)"
    echo "   - GROQ_API_KEY (required)"
    echo "   - Other keys as needed"
    echo ""
    echo "2. Test the installation:"
    echo "   python check_tools.py"
    echo ""
    echo "3. Run your first analysis:"
    echo '   python main.py "https://www.youtube.com/watch?v=your_video_id"'
    echo ""
    echo "🔗 For help, see README.md or visit: https://github.com/neuralhackers/youtube-intelligence-agent"
else
    echo "❌ Installation test failed. Please check the error messages above."
    exit 1
fi