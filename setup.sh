#!/bin/bash

# ================================================
# Smart Pest Detection System - Setup Script (macOS/Linux)
# ================================================

echo ""
echo "========================================"
echo "  SMART PEST DETECTION SYSTEM SETUP"
echo "  Linux/macOS Installation Script"
echo "========================================"
echo ""

# Check Python installation
if ! command -v python3 &> /dev/null; then
    echo "ERROR: Python 3 is not installed"
    echo "Please install Python 3.8 or higher"
    exit 1
fi

echo "[1/5] Python found:"
python3 --version

# Create virtual environment
echo ""
echo "[2/5] Creating virtual environment..."
if [ -d "venv" ]; then
    echo "Virtual environment already exists, skipping..."
else
    python3 -m venv venv
    if [ $? -ne 0 ]; then
        echo "ERROR: Failed to create virtual environment"
        exit 1
    fi
    echo "Virtual environment created successfully"
fi

# Activate virtual environment
echo ""
echo "[3/5] Activating virtual environment..."
source venv/bin/activate
if [ $? -ne 0 ]; then
    echo "ERROR: Failed to activate virtual environment"
    exit 1
fi

# Upgrade pip
echo ""
echo "[4/5] Upgrading pip..."
python -m pip install --upgrade pip setuptools wheel

# Install dependencies
echo ""
echo "[5/5] Installing dependencies..."
pip install -r requirements.txt
if [ $? -ne 0 ]; then
    echo "ERROR: Failed to install dependencies"
    echo "Please check internet connection and try again"
    exit 1
fi

# Create .env file
echo ""
echo "[6/6] Setting up configuration..."
if [ ! -f ".env" ]; then
    echo "Creating .env file from template..."
    cp .env.example .env
    echo ""
    echo "⚠️  IMPORTANT: Edit the .env file and add your Google API key!"
    echo "   Get it from: https://aistudio.google.com/app/apikey"
    echo ""
fi

# Create uploads folder
if [ ! -d "uploads" ]; then
    mkdir uploads
    echo "Created uploads folder"
fi

# Summary
echo ""
echo "========================================"
echo "  SETUP COMPLETED SUCCESSFULLY!"
echo "========================================"
echo ""
echo "Next steps:"
echo "1. Edit .env file and add your Google API key"
echo "2. Place model_epoch_9.pth in project root (if not already there)"
echo "3. Run: python app.py"
echo "4. Open browser to: http://localhost:5000"
echo ""
echo "Virtual environment is activated. To deactivate later, run: deactivate"
echo ""
