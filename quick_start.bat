@echo off
REM Black Friday Analysis - Quick Start Script for Windows
REM This script helps you set up and run the analysis quickly

echo ========================================
echo Black Friday Analysis - Quick Start
echo ========================================
echo.

REM Check Python installation
echo [1/4] Checking Python installation...
python --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Python is not installed or not in PATH
    echo Please install Python 3.8+ from https://www.python.org/
    pause
    exit /b 1
)
python --version
echo.

REM Create virtual environment
echo [2/4] Setting up virtual environment...
if not exist venv (
    echo Creating virtual environment...
    python -m venv venv
    echo Virtual environment created successfully!
) else (
    echo Virtual environment already exists.
)
echo.

REM Activate virtual environment and install dependencies
echo [3/4] Installing dependencies...
call venv\Scripts\activate.bat
pip install -r requirements.txt
echo.

REM Check for data file
echo [4/4] Checking for data file...
if not exist "data\test.csv" (
    echo WARNING: Data file not found at data\test.csv
    echo Please download the dataset from:
    echo https://www.kaggle.com/datasets/sdolezel/black-friday
    echo.
    echo Place the file in: data\test.csv
    echo.
    pause
    exit /b 1
)
echo Data file found!
echo.

REM Run analysis
echo ========================================
echo Starting analysis...
echo ========================================
echo.
python black_friday_analysis.py data\test.csv

echo.
echo ========================================
echo Analysis complete!
echo ========================================
echo.
echo Check the generated files:
echo - HTML visualizations: *.html
echo - SHAP plots: *.png
echo - Saved models: saved_models\
echo - Analysis log: analysis.log
echo.
pause
