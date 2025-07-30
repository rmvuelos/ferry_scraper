#!/usr/bin/env python3
"""
Ferry Schedule Scraper - Executable Script
Scrapes today's arrival and departure schedules and exports to Excel
"""

import sys
import os
from datetime import datetime
from scrapling.scraper import FerryScheduleScraper
from scrapling.exporter import ExcelExporter


def main():
    """Main execution function."""
    print("🚢 Ferry Schedule Scraper")
    print("=" * 50)
    
    try:
        # Initialize scraper
        scraper = FerryScheduleScraper("https://singaporecruise.com.sg/schedule/ferries/")
        
        # Scrape today's schedule
        print("🔄 Starting web scraping for today...")
        today_data = scraper.scrape_today()
        arrivals = today_data["arrivals"]
        departures = today_data["departures"]
        today = today_data["date"]
        
        print(f"\n📊 Scraping Results:")
        print(f"   • Arrivals: {len(arrivals)} schedules")
        print(f"   • Departures: {len(departures)} schedules")
        print(f"   • Total: {len(arrivals) + len(departures)} schedules")
        
        if not arrivals and not departures:
            print("⚠️  No schedules found. Please check the website URL and try again.")
            return
        
        # Export to Excel
        print(f"\n📁 Exporting to Excel...")
        exporter = ExcelExporter()
        filename = f"ferry_schedule_{today.strftime('%Y%m%d')}.xlsx"
        
        excel_path = exporter.export_to_excel(arrivals, departures, filename)
        
        print(f"\n✅ Success!")
        print(f"📄 Excel file created: {excel_path}")
        print(f"📊 File contains:")
        print(f"   • {len(arrivals)} arrival schedules")
        print(f"   • {len(departures)} departure schedules")
        print(f"   • Multiple sheets (Arrivals, Departures, All Schedules, Summary)")
        
        # Show sample data
        if arrivals or departures:
            print(f"\n📋 Sample data:")
            sample_schedules = (arrivals[:2] if arrivals else []) + (departures[:2] if departures else [])
            for i, schedule in enumerate(sample_schedules[:3], 1):
                print(f"   {i}. {schedule.trip_id} | {schedule.date} {schedule.time} | "
                      f"{schedule.from_port} → {schedule.to_port} | {schedule.direction.title()}")
        
    except KeyboardInterrupt:
        print("\n⏹️  Scraping interrupted by user")
        sys.exit(1)
    except Exception as e:
        print(f"\n❌ Error: {e}")
        print("💡 Troubleshooting tips:")
        print("   • Check your internet connection")
        print("   • Verify the website URL is correct")
        print("   • Try again in a few minutes")
        sys.exit(1)


if __name__ == "__main__":
    main() 