#!/bin/bash
# Black Friday Analysis - Quick Start Script for Linux/Mac
# This script helps you set up and run the analysis quickly

echo "========================================"
echo "Black Friday Analysis - Quick Start"
echo "========================================"
echo ""

# Check Python installation
echo "[1/4] Checking Python installation..."
if ! command -v python3 &> /dev/null; then
    echo "ERROR: Python 3 is not installed"
    echo "Please install Python 3.8+ from https://www.python.org/"
    exit 1
fi
python3 --version
echo ""

# Create virtual environment
echo "[2/4] Setting up virtual environment..."
if [ ! -d "venv" ]; then
    echo "Creating virtual environment..."
    python3 -m venv venv
    echo "Virtual environment created successfully!"
else
    echo "Virtual environment already exists."
fi
echo ""

# Activate virtual environment and install dependencies
echo "[3/4] Installing dependencies..."
source venv/bin/activate
pip install -r requirements.txt
echo ""

# Check for data file
echo "[4/4] Checking for data file..."
if [ ! -f "data/test.csv" ]; then
    echo "WARNING: Data file not found at data/test.csv"
    echo "Please download the dataset from:"
    echo "https://www.kaggle.com/datasets/sdolezel/black-friday"
    echo ""
    echo "Place the file in: data/test.csv"
    echo ""
    exit 1
fi
echo "Data file found!"
echo ""

# Run analysis
echo "========================================"
echo "Starting analysis..."
echo "========================================"
echo ""
python3 black_friday_analysis.py data/test.csv

echo ""
echo "========================================"
echo "Analysis complete!"
echo "========================================"
echo ""
echo "Check the generated files:"
echo "- HTML visualizations: *.html"
echo "- SHAP plots: *.png"
echo "- Saved models: saved_models/"
echo "- Analysis log: analysis.log"
echo ""
