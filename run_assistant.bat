@echo off
REM Voice Assistant Launcher for Windows
REM This batch file starts the voice assistant

echo.
echo ========================================
echo   VOICE ASSISTANT LAUNCHER
echo ========================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo Error: Python is not installed or not in PATH
    echo Please install Python 3.7+ from https://www.python.org
    pause
    exit /b 1
)

REM Check if required modules are installed
echo Checking dependencies...
python -c "import speech_recognition" >nul 2>&1
if errorlevel 1 (
    echo Error: speech_recognition module not found
    echo Run: pip install -r requirements.txt
    pause
    exit /b 1
)

python -c "import pyttsx3" >nul 2>&1
if errorlevel 1 (
    echo Error: pyttsx3 module not found
    echo Run: pip install -r requirements.txt
    pause
    exit /b 1
)

echo All dependencies found!
echo.
echo Starting Voice Assistant...
echo Say 'help' for available commands
echo Say 'goodbye' to exit
echo.

python main_assistant.py

pause
