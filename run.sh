#!/bin/bash

# ================================================
# Smart Pest Detection System - Run Script
# ================================================

echo ""
echo "========================================"
echo "  SMART PEST DETECTION SYSTEM"
echo "  Starting Web Application..."
echo "========================================"
echo ""

# Check if virtual environment exists
if [ ! -d "venv" ]; then
    echo "ERROR: Virtual environment not found!"
    echo "Please run setup.sh first to install dependencies"
    exit 1
fi

# Check if model file exists
if [ ! -f "model_epoch_9.pth" ]; then
    echo "WARNING: model_epoch_9.pth not found in project root!"
    echo "The system will attempt to load it, but it may fail."
    echo ""
fi

# Check if .env file exists
if [ ! -f ".env" ]; then
    echo "WARNING: .env file not found!"
    echo "Creating from template..."
    cp .env.example .env
    echo ""
    echo "IMPORTANT: Edit .env and add your Google API key!"
    echo "Get it from: https://aistudio.google.com/app/apikey"
    echo ""
fi

# Activate virtual environment
echo "Activating virtual environment..."
source venv/bin/activate

# Check uploads folder
if [ ! -d "uploads" ]; then
    mkdir uploads
    echo "Created uploads folder"
fi

# Run Flask application
echo ""
echo "========================================"
echo "  Starting Flask Server..."
echo "  URL: http://localhost:5000"
echo "  Press Ctrl+C to stop"
echo "========================================"
echo ""

python app.py
