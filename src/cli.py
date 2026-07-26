#!/usr/bin/env python3
import sys
from .calendar_manager import CalendarManager

def main():
    cm = CalendarManager()
    
    if len(sys.argv) < 2:
        print("OpsScheduler")
        print("Usage: python cli.py [add | list | search | export]")
        print("\nCommands:")
        print("  add     → Add new meeting")
        print("  list    → List upcoming meetings")
        print("  search  → Search meetings")
        print("  export  → Export all meetings to Excel report")
        return

    cmd = sys.argv[1].lower()

    if cmd == "add":
        print("➕ Add New Meeting")
        title = input("Meeting Title: ").strip()
        while True:
            dt = input("Date & Time (YYYY-MM-DD HH:MM): ").strip()
            if len(dt) == 16:  # Basic validation
                break
            print("❌ Please use format: YYYY-MM-DD HH:MM")
        
        duration = input("Duration (minutes) [60]: ") or "60"
        location = input("Location / Meeting Link: ").strip()
        notes = input("Notes: ").strip()
        
        cm.add_meeting(title, dt, duration, location=location, notes=notes)

    elif cmd == "list":
        cm.list_meetings()

    elif cmd == "search":
        keyword = input("🔍 Enter keyword to search: ").strip()
        if keyword:
            cm.search_meetings(keyword)

    elif cmd == "export":
        export_type = input("Export type - (1) All meetings or (2) Date range? [1]: ").strip() or "1"
        
        if export_type == "2":
            try:
                start_date = input("Start date (YYYY-MM-DD): ").strip()
                end_date = input("End date (YYYY-MM-DD): ").strip()
                
                # Validate dates
                from datetime import datetime
                datetime.strptime(start_date, "%Y-%m-%d")
                datetime.strptime(end_date, "%Y-%m-%d")
                
                output_path = cm.export_date_range_to_excel(start_date, end_date)
                meetings = cm.get_meetings_by_date_range(start_date, end_date)
                visits = cm.get_visits_by_date_range(start_date, end_date)
                
                print(f"✅ Excel report generated successfully!")
                print(f"📄 File saved to: {output_path}")
                print(f"📊 Meetings found: {len(meetings)}")
                print(f"📍 Visits found: {len(visits)}")
            except ValueError as e:
                print(f"❌ Invalid date format. Please use YYYY-MM-DD")
            except Exception as e:
                print(f"❌ Error generating Excel report: {e}")
        else:
            try:
                output_path = cm.export_to_excel()
                print(f"✅ Excel report generated successfully!")
                print(f"📄 File saved to: {output_path}")
            except Exception as e:
                print(f"❌ Error generating Excel report: {e}")

    else:
        print("❌ Unknown command. Use: add, list, search, or export")

if __name__ == "__main__":
    main()