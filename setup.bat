@echo off
REM ================================================
REM Smart Pest Detection System - Setup Script (Windows)
REM ================================================

echo.
echo ========================================
echo   SMART PEST DETECTION SYSTEM SETUP
echo   Windows Installation Script
echo ========================================
echo.

REM Check Python installation
python --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Python is not installed or not in PATH
    echo Please install Python 3.8 or higher from python.org
    pause
    exit /b 1
)

echo [1/5] Python found: 
python --version

REM Create virtual environment
echo.
echo [2/5] Creating virtual environment...
if exist venv (
    echo Virtual environment already exists, skipping...
) else (
    python -m venv venv
    if errorlevel 1 (
        echo ERROR: Failed to create virtual environment
        pause
        exit /b 1
    )
    echo Virtual environment created successfully
)

REM Activate virtual environment
echo.
echo [3/5] Activating virtual environment...
call venv\Scripts\activate.bat
if errorlevel 1 (
    echo ERROR: Failed to activate virtual environment
    pause
    exit /b 1
)

REM Upgrade pip
echo.
echo [4/5] Upgrading pip...
python -m pip install --upgrade pip setuptools wheel

REM Install dependencies
echo.
echo [5/5] Installing dependencies...
pip install -r requirements.txt
if errorlevel 1 (
    echo ERROR: Failed to install dependencies
    echo Please check internet connection and try again
    pause
    exit /b 1
)

REM Create .env file
echo.
echo [6/6] Setting up configuration...
if not exist .env (
    echo Creating .env file from template...
    copy .env.example .env
    echo.
    echo ⚠️  IMPORTANT: Edit the .env file and add your Google API key!
    echo   Get it from: https://aistudio.google.com/app/apikey
    echo.
)

REM Create uploads folder
if not exist uploads (
    mkdir uploads
    echo Created uploads folder
)

REM Summary
echo.
echo ========================================
echo   SETUP COMPLETED SUCCESSFULLY!
echo ========================================
echo.
echo Next steps:
echo 1. Edit .env file and add your Google API key
echo 2. Place model_epoch_9.pth in project root (if not already there)
echo 3. Run: python app.py
echo 4. Open browser to: http://localhost:5000
echo.
echo Virtual environment is activated. To deactivate later, run: deactivate
echo.
pause
