@echo off
REM setup.bat - Windows Setup Script for YouTube Intelligence Agent
REM Team: NeuralHackers

echo 🚀 Setting up YouTube Intelligence Agent - NeuralHackers
echo ==================================================

REM Check Python version
echo 📋 Checking Python installation...
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo ❌ Python is required. Please install Python 3.8+ and try again.
    pause
    exit /b 1
) else (
    python --version
    echo ✅ Python found
)

REM Check pip
echo 📦 Checking pip installation...
pip --version >nul 2>&1
if %errorlevel% neq 0 (
    echo ❌ pip is required. Please install pip and try again.
    pause
    exit /b 1
) else (
    echo ✅ pip found
)

REM Create virtual environment
echo 🏗️  Creating virtual environment...
if not exist "venv" (
    python -m venv venv
    echo ✅ Virtual environment created
) else (
    echo ✅ Virtual environment already exists
)

REM Activate virtual environment
echo 🔄 Activating virtual environment...
call venv\Scripts\activate.bat

REM Upgrade pip
echo ⬆️  Upgrading pip...
python -m pip install --upgrade pip

REM Install requirements
echo 📚 Installing dependencies...
pip install -r requirements.txt

if %errorlevel% neq 0 (
    echo ❌ Failed to install dependencies. Please check requirements.txt
    pause
    exit /b 1
) else (
    echo ✅ Dependencies installed successfully
)

REM Setup environment file
echo ⚙️  Setting up environment configuration...
if not exist ".env" (
    copy .env.example .env
    echo ✅ Environment file created (.env)
    echo 📝 Please edit .env file with your API keys
) else (
    echo ✅ Environment file already exists
)

REM Create output directories
echo 📁 Creating output directories...
if not exist "demo_outputs" mkdir demo_outputs
if not exist "logs" mkdir logs
if not exist "temp" mkdir temp
echo ✅ Directories created

REM Test installation
echo 🧪 Testing installation...
python -c "import composio, groq, yt_dlp; print('✅ Core modules imported successfully')"

if %errorlevel% neq 0 (
    echo ❌ Installation test failed. Please check the error messages above.
    pause
    exit /b 1
)

echo.
echo 🎉 Setup completed successfully!
echo.
echo 📋 Next steps:
echo 1. Edit .env file with your API keys:
echo    - COMPOSIO_API_KEY (required)
echo    - GROQ_API_KEY (required)
echo    - Other keys as needed
echo.
echo 2. Test the installation:
echo    python check_tools.py
echo.
echo 3. Run your first analysis:
echo    python main.py "https://www.youtube.com/watch?v=your_video_id"
echo.
echo 🔗 For help, see README.md or visit: https://github.com/neuralhackers/youtube-intelligence-agent

pause