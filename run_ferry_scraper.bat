@echo off
title Ferry Schedule Scraper
echo Starting Ferry Schedule Scraper...
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Python is not installed or not in PATH
    echo Please install Python from https://python.org
    pause
    exit /b 1
)

REM Check if required packages are installed
python -c "import customtkinter, tkcalendar" >nul 2>&1
if errorlevel 1 (
    echo Installing required packages...
    pip install customtkinter tkcalendar
    if errorlevel 1 (
        echo ERROR: Failed to install required packages
        pause
        exit /b 1
    )
)

REM Run the GUI
echo Launching Ferry Schedule Scraper GUI...
python ferry_gui.py

REM If there was an error, pause to show the message
if errorlevel 1 (
    echo.
    echo An error occurred while running the application.
    pause
) 