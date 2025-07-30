#!/usr/bin/env python3
"""
Modern Ferry Schedule Scraper GUI
A beautiful and functional interface for scraping ferry schedules
"""

import customtkinter as ctk
import tkinter as tk
from tkinter import filedialog, messagebox, ttk
from tkcalendar import DateEntry
from datetime import date, datetime, timedelta
import threading
import os
import sys
from pathlib import Path
import time # Added for time.sleep

# Import our scraper modules
from scrapling.scraper import FerryScheduleScraper
from scrapling.exporter import ExcelExporter

# Set appearance mode and color theme
ctk.set_appearance_mode("dark")  # Modes: "System" (standard), "Dark", "Light"
ctk.set_default_color_theme("blue")  # Themes: "blue" (standard), "green", "dark-blue"


class FerryScraperGUI:
    """Modern GUI for the Ferry Schedule Scraper"""
    
    def __init__(self):
        self.root = ctk.CTk()
        self.root.title("Ferry Schedule Scraper")
        self.root.geometry("700x500")
        self.root.minsize(500, 400)
        
        # Initialize variables
        self.today_var = ctk.BooleanVar(value=False)
        self.output_folder = ctk.StringVar()
        self.status_var = ctk.StringVar(value="Ready to scrape")
        self.warning_var = ctk.StringVar()
        
        # Initialize scraper and exporter
        self.scraper = None
        self.exporter = None
        
        # Create GUI
        self.create_widgets()
        self.setup_layout()
        
        # Set up file change monitoring
        self.output_folder.trace("w", self.check_file_overwrite)
        self.filename_entry.bind("<KeyRelease>", self.check_file_overwrite)
        
    def create_widgets(self):
        """Create all GUI widgets"""
        
        # Create main scrollable frame
        self.main_frame = ctk.CTkScrollableFrame(self.root)
        
        # Main title
        self.title_label = ctk.CTkLabel(
            self.main_frame, 
            text="🚢 Ferry Schedule Scraper", 
            font=ctk.CTkFont(size=24, weight="bold")
        )
        
        # Timeframe section
        self.timeframe_frame = ctk.CTkFrame(self.main_frame)
        self.timeframe_label = ctk.CTkLabel(
            self.timeframe_frame, 
            text="Timeframe", 
            font=ctk.CTkFont(size=16, weight="bold")
        )
        
        # Today checkbox (left side)
        self.today_checkbox = ctk.CTkCheckBox(
            self.timeframe_frame,
            text="Scrape today's schedule",
            variable=self.today_var,
            command=self.on_today_changed
        )
        
        # Date range section (right side)
        self.date_frame = ctk.CTkFrame(self.timeframe_frame)
        self.date_label = ctk.CTkLabel(
            self.date_frame, 
            text="Custom Date Range:"
        )
        
        # Start date
        self.start_date_label = ctk.CTkLabel(self.date_frame, text="Start Date:")
        self.start_date_picker = DateEntry(
            self.date_frame,
            date_pattern='yyyy-mm-dd',
            state='readonly',
            disabledbackground='gray',
            disabledforeground='white'
        )
        
        # End date
        self.end_date_label = ctk.CTkLabel(self.date_frame, text="End Date:")
        self.end_date_picker = DateEntry(
            self.date_frame,
            date_pattern='yyyy-mm-dd',
            state='readonly',
            disabledbackground='gray',
            disabledforeground='white'
        )
        
        # Warning label
        self.warning_label = ctk.CTkLabel(
            self.timeframe_frame,
            text="⚠️  Large date ranges may take significant time",
            text_color="orange",
            font=ctk.CTkFont(size=12)
        )
        
        # Output section
        self.output_frame = ctk.CTkFrame(self.main_frame)
        self.output_label = ctk.CTkLabel(
            self.output_frame, 
            text="Output Settings", 
            font=ctk.CTkFont(size=16, weight="bold")
        )
        
        # Output folder
        self.folder_label = ctk.CTkLabel(self.output_frame, text="Output Folder:")
        self.folder_entry = ctk.CTkEntry(
            self.output_frame,
            textvariable=self.output_folder,
            placeholder_text="Select output folder..."
        )
        self.browse_button = ctk.CTkButton(
            self.output_frame,
            text="Browse",
            command=self.browse_folder,
            width=100
        )
        
        # Filename
        self.filename_label = ctk.CTkLabel(self.output_frame, text="Filename:")
        self.filename_entry = ctk.CTkEntry(
            self.output_frame,
            placeholder_text="ferry_schedule.xlsx"
        )
        
        # Status section
        self.status_frame = ctk.CTkFrame(self.main_frame)
        self.status_label = ctk.CTkLabel(
            self.status_frame,
            text="Status",
            font=ctk.CTkFont(size=16, weight="bold")
        )
        
        self.status_text = ctk.CTkLabel(
            self.status_frame,
            textvariable=self.status_var,
            font=ctk.CTkFont(size=12),
            wraplength=400
        )
        
        # Warning label for file overwrite
        self.warning_text = ctk.CTkLabel(
            self.status_frame,
            textvariable=self.warning_var,
            font=ctk.CTkFont(size=12),
            text_color="orange",
            wraplength=400
        )
        
        # Action buttons
        self.button_frame = ctk.CTkFrame(self.main_frame)
        self.scrape_button = ctk.CTkButton(
            self.button_frame,
            text="🚀 Start Scraping",
            command=self.start_scraping,
            height=40,
            font=ctk.CTkFont(size=16, weight="bold")
        )
        
    def setup_layout(self):
        """Setup the layout of all widgets"""
        
        # Configure main frame
        self.main_frame.pack(fill="both", expand=True, padx=20, pady=20)
        
        # Title
        self.title_label.pack(pady=(0, 20))
        
        # Timeframe section
        self.timeframe_frame.pack(fill="x", pady=(0, 20))
        self.timeframe_frame.grid_columnconfigure(1, weight=1)
        
        self.timeframe_label.grid(row=0, column=0, columnspan=2, padx=10, pady=(10, 5), sticky="w")
        
        # Today checkbox (left side)
        self.today_checkbox.grid(row=1, column=0, padx=10, pady=5, sticky="w")
        
        # Date frame (right side)
        self.date_frame.grid(row=1, column=1, padx=10, pady=5, sticky="ew")
        self.date_frame.grid_columnconfigure(1, weight=1)
        self.date_frame.grid_columnconfigure(3, weight=1)
        
        self.date_label.grid(row=0, column=0, columnspan=4, padx=10, pady=5, sticky="w")
        
        self.start_date_label.grid(row=1, column=0, padx=10, pady=5, sticky="w")
        self.start_date_picker.grid(row=1, column=1, padx=10, pady=5, sticky="ew")
        
        self.end_date_label.grid(row=1, column=2, padx=10, pady=5, sticky="w")
        self.end_date_picker.grid(row=1, column=3, padx=10, pady=5, sticky="ew")
        
        self.warning_label.grid(row=2, column=0, columnspan=2, padx=10, pady=5, sticky="w")
        
        # Output section
        self.output_frame.pack(fill="x", pady=(0, 20))
        self.output_frame.grid_columnconfigure(1, weight=1)
        
        self.output_label.grid(row=0, column=0, columnspan=3, padx=10, pady=(10, 5), sticky="w")
        
        self.folder_label.grid(row=1, column=0, padx=10, pady=5, sticky="w")
        self.folder_entry.grid(row=1, column=1, padx=10, pady=5, sticky="ew")
        self.browse_button.grid(row=1, column=2, padx=10, pady=5)
        
        self.filename_label.grid(row=2, column=0, padx=10, pady=5, sticky="w")
        self.filename_entry.grid(row=2, column=1, columnspan=2, padx=10, pady=5, sticky="ew")
        
        # Status section
        self.status_frame.pack(fill="x", pady=(0, 20))
        
        self.status_label.pack(anchor="w", padx=10, pady=(10, 5))
        self.status_text.pack(anchor="w", padx=10, pady=(0, 5))
        self.warning_text.pack(anchor="w", padx=10, pady=(0, 10))
        
        # Button section - centered single button
        self.button_frame.pack(fill="x", pady=(0, 20))
        self.button_frame.grid_columnconfigure(0, weight=1)
        
        self.scrape_button.grid(row=0, column=0, padx=10, pady=10)
        
        # Initialize date pickers
        self.on_today_changed()
        
    def on_today_changed(self):
        """Handle today checkbox changes"""
        if self.today_var.get():
            # Hide date pickers
            self.date_frame.grid_remove()
        else:
            # Show date pickers
            self.date_frame.grid()
            
    def check_file_overwrite(self, *args):
        """Check if the file will be overwritten and show warning"""
        folder = self.output_folder.get()
        filename = self.filename_entry.get() or "ferry_schedule.xlsx"
        
        if not filename.endswith('.xlsx'):
            filename += '.xlsx'
            
        if folder and filename:
            file_path = os.path.join(folder, filename)
            if os.path.exists(file_path):
                self.warning_var.set("⚠️  Warning: The file will be overwritten")
            else:
                self.warning_var.set("")
        else:
            self.warning_var.set("")
            
    def browse_folder(self):
        """Open folder browser dialog"""
        folder = filedialog.askdirectory()
        if folder:
            self.output_folder.set(folder)
            
    def validate_inputs(self):
        """Validate all user inputs"""
        errors = []
        
        # Check if output folder is selected
        if not self.output_folder.get():
            errors.append("Please select an output folder")
            
        # Check date range if not using today
        if not self.today_var.get():
            try:
                start_date = self.start_date_picker.get_date()
                end_date = self.end_date_picker.get_date()
                
                if start_date > end_date:
                    errors.append("Start date cannot be after end date")
                    
                if (end_date - start_date).days > 30:
                    errors.append("Date range cannot exceed 30 days")
                    
            except Exception as e:
                errors.append(f"Invalid date format: {e}")
                
        return errors
        
    def update_status(self, status):
        """Update status text"""
        self.status_var.set(status)
        self.root.update()
        
    def start_scraping(self):
        """Start the scraping process in a separate thread"""
        # Validate inputs
        errors = self.validate_inputs()
        if errors:
            messagebox.showerror("Validation Error", "\n".join(errors))
            return
            
        # Disable button during scraping
        self.scrape_button.configure(state="disabled")
        
        # Start scraping in separate thread
        thread = threading.Thread(target=self.scrape_data)
        thread.daemon = True
        thread.start()
        
    def scrape_data(self):
        """Perform the actual scraping (runs in separate thread)"""
        try:
            self.update_status("Initializing scraper...")
            
            # Initialize scraper
            self.scraper = FerryScheduleScraper()
            self.exporter = ExcelExporter()
            
            # Determine date range
            if self.today_var.get():
                start_date = end_date = date.today()
                self.update_status(f"Scraping data from: {start_date}")
            else:
                start_date = self.start_date_picker.get_date()
                end_date = self.end_date_picker.get_date()
                
                # For date ranges, we need to track current date being scraped
                current_date = start_date
                while current_date <= end_date:
                    self.update_status(f"Scraping data from: {current_date}")
                    
                    # Scrape arrivals and departures for current date
                    arrivals = self.scraper.scrape_arrivals(current_date)
                    time.sleep(1)  # Small delay between requests
                    departures = self.scraper.scrape_departures(current_date)
                    time.sleep(1)  # Small delay between requests
                    
                    # Store results (we'll combine them later)
                    if current_date == start_date:
                        all_arrivals = arrivals
                        all_departures = departures
                    else:
                        all_arrivals.extend(arrivals)
                        all_departures.extend(departures)
                    
                    current_date += timedelta(days=1)
                
                # Create data structure for export
                data = {
                    "arrivals": all_arrivals,
                    "departures": all_departures,
                    "date_range": (start_date, end_date)
                }
                
            # For today's schedule, use the existing method
            if self.today_var.get():
                data = self.scraper.scrape_today()
                
            arrivals = data["arrivals"]
            departures = data["departures"]
            
            self.update_status("Processing results...")
            
            if not arrivals and not departures:
                self.update_status("No data found")
                return
                
            # Export to Excel
            self.update_status("Exporting to Excel...")
            
            filename = self.filename_entry.get() or "ferry_schedule.xlsx"
            if not filename.endswith('.xlsx'):
                filename += '.xlsx'
                
            output_path = os.path.join(self.output_folder.get(), filename)
            
            excel_path = self.exporter.export_to_excel(arrivals, departures, output_path)
            
            self.update_status("Done")
            messagebox.showinfo("Success", f"Data successfully scraped and saved to:\n{excel_path}")
            
        except Exception as e:
            error_msg = f"Error during scraping: {str(e)}"
            self.update_status("Error occurred")
            messagebox.showerror("Scraping Error", error_msg)
            
        finally:
            # Re-enable button
            self.scrape_button.configure(state="normal")
            
    def run(self):
        """Start the GUI application"""
        self.root.mainloop()


def main():
    """Main function to start the GUI"""
    app = FerryScraperGUI()
    app.run()


if __name__ == "__main__":
    main() 