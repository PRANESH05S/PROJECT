@echo off
REM ================================================
REM Smart Pest Detection System - Run Script
REM ================================================

echo.
echo ========================================
echo   SMART PEST DETECTION SYSTEM
echo   Starting Web Application...
echo ========================================
echo.

REM Check if virtual environment exists
if not exist venv (
    echo ERROR: Virtual environment not found!
    echo Please run setup.bat first to install dependencies
    pause
    exit /b 1
)

REM Check if model file exists
if not exist model_epoch_9.pth (
    echo WARNING: model_epoch_9.pth not found in project root!
    echo The system will attempt to load it, but it may fail.
    echo.
)

REM Check if .env file exists
if not exist .env (
    echo WARNING: .env file not found!
    echo Creating from template...
    copy .env.example .env
    echo.
    echo IMPORTANT: Edit .env and add your Google API key!
    echo Get it from: https://aistudio.google.com/app/apikey
    echo.
    pause
)

REM Activate virtual environment
echo Activating virtual environment...
call venv\Scripts\activate.bat

REM Check uploads folder
if not exist uploads (
    mkdir uploads
    echo Created uploads folder
)

REM Run Flask application
echo.
echo ========================================
echo   Starting Flask Server...
echo   URL: http://localhost:5000
echo   Press Ctrl+C to stop
echo ========================================
echo.

python app.py

pause
