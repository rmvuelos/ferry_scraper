# Ferry Schedule Scraper Launcher
# Right-click this file and select "Run with PowerShell"

Write-Host "🚢 Ferry Schedule Scraper" -ForegroundColor Cyan
Write-Host "Starting application..." -ForegroundColor Green
Write-Host ""

# Check if Python is installed
try {
    $pythonVersion = python --version 2>&1
    Write-Host "✓ Python found: $pythonVersion" -ForegroundColor Green
} catch {
    Write-Host "❌ ERROR: Python is not installed or not in PATH" -ForegroundColor Red
    Write-Host "Please install Python from https://python.org" -ForegroundColor Yellow
    Read-Host "Press Enter to exit"
    exit 1
}

# Check if required packages are installed
try {
    python -c "import customtkinter, tkcalendar" 2>$null
    Write-Host "✓ Required packages are installed" -ForegroundColor Green
} catch {
    Write-Host "📦 Installing required packages..." -ForegroundColor Yellow
    try {
        pip install customtkinter tkcalendar
        Write-Host "✓ Packages installed successfully" -ForegroundColor Green
    } catch {
        Write-Host "❌ ERROR: Failed to install required packages" -ForegroundColor Red
        Read-Host "Press Enter to exit"
        exit 1
    }
}

# Run the GUI
Write-Host "🚀 Launching Ferry Schedule Scraper GUI..." -ForegroundColor Green
Write-Host ""

try {
    python ferry_gui.py
} catch {
    Write-Host "❌ An error occurred while running the application" -ForegroundColor Red
    Read-Host "Press Enter to exit"
} 