@echo off
echo.
echo ====================================
echo   VIBEATHON AI Chatbot Launcher
echo ====================================
echo.
echo Starting your AI chatbot...
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Python is not installed or not in PATH
    echo Please install Python from https://python.org
    echo Make sure to check "Add Python to PATH" during installation
    pause
    exit /b 1
)

REM Check if requirements are installed
if not exist "__pycache__" (
    echo Installing dependencies... This may take a few minutes on first run.
    echo.
    pip install -r requirements.txt
    if errorlevel 1 (
        echo ERROR: Failed to install dependencies
        echo Please run: pip install -r requirements.txt
        pause
        exit /b 1
    )
)

REM Start the Flask app
echo.
echo ====================================
echo   Chatbot is starting up...
echo   Please wait for AI models to load
echo ====================================
echo.
echo Once you see "Running on http://127.0.0.1:5000"
echo Open your browser and go to: http://localhost:5000
echo.
echo Press Ctrl+C to stop the chatbot
echo ====================================
echo.

python app.py

echo.
echo Chatbot stopped.
pause