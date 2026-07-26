@echo off
REM Calendar Manager Launcher
REM This batch file runs the Calendar Manager application

cd /d "%~dp0"

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo Python is not installed or not in PATH.
    echo Please install Python 3.8 or later from https://www.python.org
    echo Make sure to check "Add Python to PATH" during installation.
    pause
    exit /b 1
)

REM Check if required packages are installed
python -c "import tkinter; import flask; import openpyxl; import dateutil; import rich; import questionary" >nul 2>&1
if errorlevel 1 (
    echo Installing required packages...
    pip install -r requirements.txt
)

REM Run the application
python run.py
if errorlevel 1 (
    echo An error occurred while running Calendar Manager.
    pause
)
