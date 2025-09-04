# 🚢 Ferry Schedule Scraper

**Get ferry schedules from Singapore Cruise Centre automatically and save them to Excel files.**

This application helps you avoid manually checking ferry schedules by automatically downloading the latest schedule information and organizing it into easy-to-read Excel files.

## 🎯 What This Does

Instead of visiting the Singapore Cruise Centre website every time you need ferry schedule information, this tool:

- **Automatically downloads** the latest ferry schedules from the official website
- **Organizes the data** into a clean Excel file with multiple sheets
- **Shows both arrivals and departures** with all the details you need
- **Works for any date** - today's schedule or any date range you choose

## 🚀 How to Use (Super Simple!)

### Step 1: Double-Click and Run
1. **Double-click** the file `run_ferry_scraper.bat`
2. The application will automatically:
   - Check if everything is installed correctly
   - Install any missing components
   - Open a user-friendly window

### Step 2: Choose Your Options
In the window that opens, you can:
- **Select "Today's Schedule"** for the current day, OR
- **Pick a date range** using the calendar
- **Choose where to save** your Excel file
- **Name your file** (or use the default name)

### Step 3: Start Scraping
Click the **"🚀 Start Scraping"** button and watch as it:
- Connects to the ferry website
- Downloads the schedule data
- Creates your Excel file
- Shows you the results

## 📊 What You Get

Your Excel file will contain **4 organized sheets**:

1. **Arrivals** - All incoming ferries
2. **Departures** - All outgoing ferries  
3. **All Schedules** - Combined view sorted by time
4. **Summary** - Statistics and counts by date

Each ferry entry includes:
- Trip ID and route information
- Departure/arrival times
- Vessel name and operator
- Boarding times and status
- Any delays or cancellations

## 🏗️ How It Works

```mermaid
graph LR
    A[You click run_ferry_scraper.bat] --> B[Application opens]
    B --> C[You select dates and folder]
    C --> D[Click Start Scraping]
    D --> E[Downloads from website]
    E --> F[Organizes data]
    F --> G[Creates Excel file]
    G --> H[Shows success message]
```

## 📁 What's in This Folder

```
ferry_scraper/
├── 🚀 run_ferry_scraper.bat    ← **START HERE** (double-click this)
├── 🚀 run_ferry_scraper.ps1    ← Alternative for PowerShell users
├── 📱 ferry_gui.py             ← The main application
├── 📋 ferry_scraper.py         ← Command-line version
├── 📚 HOW_TO_RUN.md           ← Detailed instructions
└── 📦 scrapling/              ← The core program files
```

## 🔧 If Something Goes Wrong

### "Python is not recognized"
- Download and install Python from https://python.org
- Make sure to check "Add Python to PATH" during installation

### The batch file doesn't work
- Try right-clicking `run_ferry_scraper.ps1` and select "Run with PowerShell"
- Or open Command Prompt in this folder and type: `python ferry_gui.py`

### Missing packages error
- The batch file should install these automatically
- If not, open Command Prompt and type: `pip install customtkinter tkcalendar`

## 💡 Tips for Best Results

- **Internet connection required** - The app needs to connect to the ferry website
- **Be patient** - Large date ranges take longer to process
- **Check the status** - The app shows real-time progress
- **File warnings** - The app warns if you're about to overwrite an existing file

## 🎨 Features

✅ **Modern Interface** - Clean, dark theme that's easy on the eyes  
✅ **Date Selection** - Pick today or any date range  
✅ **Real-time Progress** - See exactly what's happening  
✅ **File Protection** - Warnings before overwriting files  
✅ **Excel Export** - Professional formatting with multiple sheets  
✅ **Error Prevention** - Validates your choices before starting  

## 📞 Need Help?

If you run into any issues:
1. Make sure you have Python installed from https://python.org
2. Try running the batch file as Administrator (right-click → "Run as administrator")
3. Check that you have an internet connection
4. Look at the console window for any error messages

---

**That's it!** Just double-click `run_ferry_scraper.bat` and you're ready to go. No technical knowledge required!