"""Excel export functionality for ferry schedules."""

import pandas as pd
from datetime import datetime, timedelta
from typing import List, Dict, Optional
from .models import FerryRow


class ExcelExporter:
    """Export ferry schedules to Excel format."""
    
    def __init__(self):
        self.weekdays = ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun']
    
    def format_schedule_for_excel(self, ferry_rows: List[FerryRow]) -> pd.DataFrame:
        """Convert ferry rows to Excel-friendly format."""
        data = []
        for row in ferry_rows:
            # Get day name (Mon, Tue, etc.)
            day_name = row.date.strftime('%a')[:3]
            
            data.append({
                'Date': row.date.strftime('%Y-%m-%d'),
                'Day': day_name,
                'Time': row.time.strftime('%H:%M'),
                'Trip ID': row.trip_id,
                'From': row.from_port,
                'To': row.to_port,
                'Vessel': row.vessel_name,
                'Operator': row.operator,
                'Status': row.status,
                'Type': row.direction.title(),  # Arrival/Departure
                'Boarding Time': row.boarding_time or '',
                'Boarding Close Time': row.boarding_close_time or '',
                'Scheduled Departure': row.scheduled_departure or '',
                'Estimated Departure': row.estimated_departure or '',
                'Scheduled Arrival': row.scheduled_arrival or '',
                'Estimated Arrival': row.estimated_arrival or '',
            })
        
        return pd.DataFrame(data)
    
    def export_to_excel(self, arrivals: List[FerryRow], departures: List[FerryRow], 
                        filename: str, include_summary: bool = True) -> str:
        """
        Export both arrivals and departures to Excel.
        
        Args:
            arrivals: List of arrival ferry rows
            departures: List of departure ferry rows
            filename: Output Excel filename
            include_summary: Whether to include summary sheet
            
        Returns:
            Path to the created Excel file
        """
        print(f"Exporting {len(arrivals)} arrivals and {len(departures)} departures to Excel...")
        
        # Create Excel writer
        with pd.ExcelWriter(filename, engine='openpyxl') as writer:
            
            # Export arrivals
            if arrivals:
                arrivals_df = self.format_schedule_for_excel(arrivals)
                arrivals_df.to_excel(writer, sheet_name='Arrivals', index=False)
                print(f"✓ Exported {len(arrivals)} arrivals")
            
            # Export departures
            if departures:
                departures_df = self.format_schedule_for_excel(departures)
                departures_df.to_excel(writer, sheet_name='Departures', index=False)
                print(f"✓ Exported {len(departures)} departures")
            
            # Create combined sheet
            all_schedules = arrivals + departures
            if all_schedules:
                combined_df = self.format_schedule_for_excel(all_schedules)
                # Sort by date, then by time, then by type
                combined_df = combined_df.sort_values(['Date', 'Time', 'Type'])
                combined_df.to_excel(writer, sheet_name='All Schedules', index=False)
                print(f"✓ Exported combined schedule with {len(all_schedules)} total trips")
            
            # Add summary sheet if requested
            if include_summary:
                self._add_summary_sheet(writer, arrivals, departures)
        
        print(f"✅ Excel file created: {filename}")
        return filename
    
    def _add_summary_sheet(self, writer, arrivals: List[FerryRow], departures: List[FerryRow]):
        """Add a summary sheet with statistics."""
        summary_data = []
        
        # Count by date and type
        all_schedules = arrivals + departures
        date_counts = {}
        
        for schedule in all_schedules:
            date_str = schedule.date.strftime('%Y-%m-%d')
            if date_str not in date_counts:
                date_counts[date_str] = {'arrivals': 0, 'departures': 0}
            
            if schedule.direction == 'arrival':
                date_counts[date_str]['arrivals'] += 1
            else:
                date_counts[date_str]['departures'] += 1
        
        # Create summary data
        for date_str, counts in sorted(date_counts.items()):
            date_obj = datetime.strptime(date_str, '%Y-%m-%d').date()
            day_name = date_obj.strftime('%a')[:3]
            
            summary_data.append({
                'Date': date_str,
                'Day': day_name,
                'Arrivals': counts['arrivals'],
                'Departures': counts['departures'],
                'Total': counts['arrivals'] + counts['departures']
            })
        
        if summary_data:
            summary_df = pd.DataFrame(summary_data)
            summary_df.to_excel(writer, sheet_name='Summary', index=False)
            print("✓ Added summary sheet")
    
    def export_weekly_schedule(self, weekly_data: Dict, filename: Optional[str] = None) -> str:
        """
        Export weekly schedule data.
        
        Args:
            weekly_data: Dictionary with 'arrivals', 'departures', and 'date_range' keys
            filename: Optional filename, will generate one if not provided
            
        Returns:
            Path to the created Excel file
        """
        if filename is None:
            today = datetime.now().strftime('%Y%m%d')
            filename = f"ferry_schedule_{today}.xlsx"
        
        arrivals = weekly_data.get('arrivals', [])
        departures = weekly_data.get('departures', [])
        
        return self.export_to_excel(arrivals, departures, filename) 