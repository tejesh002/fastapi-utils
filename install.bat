@echo off
REM Installation script for fastapi-utils (Windows)

echo 🚀 Installing fastapi-utils...

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo ❌ Python is not installed. Please install Python 3.8 or higher.
    exit /b 1
)

echo ✅ Python version:
python --version

REM Create virtual environment if it doesn't exist
if not exist "venv" (
    echo 📦 Creating virtual environment...
    python -m venv venv
)

REM Activate virtual environment
echo 🔧 Activating virtual environment...
call venv\Scripts\activate.bat

REM Upgrade pip
echo ⬆️  Upgrading pip...
python -m pip install --upgrade pip

REM Install dependencies
echo 📥 Installing dependencies...
pip install -r requirements.txt

REM Install package in development mode
echo 📦 Installing fastapi-utils in development mode...
pip install -e .

echo.
echo ✅ Installation complete!
echo.
echo To use fastapi-utils, activate the virtual environment:
echo   venv\Scripts\activate
echo.
echo Then import it in your Python code:
echo   from fastapi_utils import encrypt, decrypt, generate_key

pause

