# 🚢 Ferry Schedule Scraper - How to Run

## Quick Start (Easiest Method)

### Option 1: Double-click the batch file
1. **Double-click** `run_ferry_scraper.bat`
2. The application will automatically:
   - Check if Python is installed
   - Install required packages if needed
   - Launch the GUI

### Option 2: PowerShell (Alternative)
1. **Right-click** `run_ferry_scraper.ps1`
2. Select **"Run with PowerShell"**
3. The application will launch with colored output

## Manual Method (If the above doesn't work)

### Prerequisites
1. **Install Python** from https://python.org
2. **Open Command Prompt** or PowerShell in this folder

### Install Dependencies
```bash
pip install customtkinter tkcalendar
```

### Run the Application
```bash
python ferry_gui.py
```

## Troubleshooting

### "Python is not recognized"
- Install Python from https://python.org
- Make sure to check "Add Python to PATH" during installation

### "Module not found" errors
- Run: `pip install customtkinter tkcalendar`

### GUI doesn't appear
- Make sure you're in the correct folder
- Try running: `python ferry_gui.py` directly

### Permission errors
- Run Command Prompt as Administrator
- Or use the PowerShell script instead

## Features

✅ **Modern Dark Theme** - Beautiful interface  
✅ **Date Range Selection** - Choose custom dates or today  
✅ **Real-time Progress** - See what's being scraped  
✅ **File Overwrite Warnings** - Prevents accidental overwrites  
✅ **Excel Export** - Multiple sheets with detailed data  
✅ **Input Validation** - Prevents errors before scraping  

## Support

If you encounter any issues:
1. Make sure Python 3.8+ is installed
2. Check that all dependencies are installed
3. Try running the batch file as Administrator
4. Check the console output for error messages

---

**Note**: The application requires an internet connection to scrape ferry schedules from the website. 