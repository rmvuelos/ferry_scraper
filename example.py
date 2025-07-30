#!/usr/bin/env python3
"""Example usage of the Scrapling ferry schedule parser."""

import json
from scrapling import parse_schedule_html, diff_schedules, print_diff


def main():
    """Demonstrate the parser with sample data."""
    
    # Sample HTML with ferry schedule data (based on the provided extract)
    sample_html = '''
    <html>
    <head><title>Ferry Departures Schedule</title></head>
    <body>
    <p style="display: none;">[{"trip_code":"RWIN1430","origin":"HFPT","destination":"MTSFT","departure_status":"CONFIRMED","arrival_status":"CONFIRMED","checkin_status":"CONFIRMED","pre_imm_status":"CONFIRMED","boarding_status":"CONFIRMED","boarding_time":"14:10","boarding_close_time":"14:15","pre_imm_time":"","pontoon_status":"CONFIRMED","trip_date":"20250805","stb":"14:40","stu":"14:30","atb":"","atu":"","etb":"14:40","etu":"14:30","vessel_name":"HERON SPIRIT","ferry_operator":"INDOFALCON PTE LTD","checked_in":2,"total_checked_in":2,"pre_imm":0,"total_pre_imm":2,"boarding":0,"total_boarding":0,"pontoon":0,"total_pontoon":0},{"trip_code":"RFPE1610","origin":"HFPT","destination":"BTC","departure_status":"CONFIRMED","arrival_status":"CONFIRMED","checkin_status":"CONFIRMED","pre_imm_status":"CONFIRMED","boarding_status":"CONFIRMED","boarding_time":"15:50","boarding_close_time":"15:55","pre_imm_time":"","pontoon_status":"CONFIRMED","trip_date":"20250805","stb":"16:20","stu":"16:10","atb":"","atu":"","etb":"16:20","etu":"16:10","vessel_name":"QUEEN STAR 8","ferry_operator":"SINDO FERRY PTE LTD","checked_in":0,"total_checked_in":0,"pre_imm":0,"total_pre_imm":0,"boarding":0,"total_boarding":0,"pontoon":0,"total_pontoon":0},{"trip_code":"RSDI0920","origin":"HFPT","destination":"SFT","departure_status":"CANCELLED","arrival_status":"CANCELLED","checkin_status":"CONFIRMED","pre_imm_status":"CONFIRMED","boarding_status":"CONFIRMED","boarding_time":"09:00","boarding_close_time":"09:05","pre_imm_time":"","pontoon_status":"CONFIRMED","trip_date":"20250805","stb":"09:10","stu":"09:20","atb":"","atu":"","etb":"09:10","etu":"09:20","vessel_name":"BATAMFAST 19","ferry_operator":"BATAMFAST PTE LTD","checked_in":0,"total_checked_in":0,"pre_imm":0,"total_pre_imm":0,"boarding":0,"total_boarding":0,"pontoon":0,"total_pontoon":0}]</p>
    </body>
    </html>
    '''
    
    print("🚢 Scrapling Ferry Schedule Parser Example")
    print("=" * 50)
    
    # Parse the HTML
    print("\n1. Parsing ferry schedule HTML...")
    try:
        rows = parse_schedule_html(sample_html)
        print(f"✅ Successfully parsed {len(rows)} ferry trips")
        
        # Display parsed data
        print("\n2. Parsed Ferry Trips:")
        print("-" * 30)
        for i, row in enumerate(rows, 1):
            print(f"{i}. {row.trip_id}")
            print(f"   Route: {row.from_port} → {row.to_port}")
            print(f"   Time: {row.date} at {row.time}")
            print(f"   Vessel: {row.vessel_name}")
            print(f"   Operator: {row.operator}")
            print(f"   Status: {row.status}")
            if row.boarding_time:
                print(f"   Boarding: {row.boarding_time}")
            print()
        
        # Demonstrate change detection
        print("3. Change Detection Example:")
        print("-" * 30)
        
        # Create a modified version of the schedule
        modified_rows = rows.copy()
        if len(modified_rows) > 0:
            # Simulate a status change
            modified_rows[0] = modified_rows[0].model_copy(update={"status": "CANCELLED"})
            
            # Compare schedules
            diff = diff_schedules(rows, modified_rows)
            print_diff(diff)
        
        # Export to JSON
        print("\n4. JSON Export Example:")
        print("-" * 30)
        json_data = [row.model_dump() for row in rows]
        print(json.dumps(json_data, indent=2, default=str))
        
    except Exception as e:
        print(f"❌ Error parsing HTML: {e}")


if __name__ == "__main__":
    main() 