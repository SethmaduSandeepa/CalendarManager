import json
import sqlite3
from datetime import datetime
from pathlib import Path
from .utils import get_project_root

class CalendarManager:
    def __init__(self):
        self.root = get_project_root()
        self.data_file = self.root / "data" / "meetings.json"
        self.visits_file = self.root / "data" / "visits.json"
        self.db_file = self.root / "data" / "calendar.db"
        self.data_file.parent.mkdir(parents=True, exist_ok=True)
        self._init_db()
        self.meetings = self.load_meetings()
        self.visits = self.load_visits()
    
    def _init_db(self):
        """Initialize SQLite database with required tables"""
        conn = sqlite3.connect(self.db_file)
        cursor = conn.cursor()
        
        # Create meetings table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS meetings (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                date_time TEXT NOT NULL,
                duration INTEGER,
                attendees TEXT,
                location TEXT,
                issue_discussed TEXT,
                corrective_action TEXT,
                responsible_person TEXT,
                note_who TEXT,
                note_when TEXT,
                status TEXT DEFAULT 'Not Started',
                transcript TEXT,
                minutes_items TEXT,
                created_at TEXT NOT NULL
            )
        ''')
        
        # Create visits table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS visits (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                company_name TEXT,
                area_manager TEXT,
                branch_location TEXT,
                date_time TEXT NOT NULL,
                purpose TEXT,
                remark TEXT,
                followup_dates TEXT,
                visitor_name TEXT,
                duration INTEGER,
                location TEXT,
                attendees TEXT,
                notes TEXT,
                transcript TEXT,
                status TEXT DEFAULT 'Completed',
                created_at TEXT NOT NULL
            )
        ''')
        
        conn.commit()
        conn.close()
        
        # Migrate schema if needed
        self._migrate_schema()
        
        # Migrate existing JSON data to SQLite
        self._migrate_json_to_db()
    
    def _migrate_schema(self):
        """Migrate database schema to add new columns if they don't exist"""
        conn = sqlite3.connect(self.db_file)
        cursor = conn.cursor()
        
        # Check if the meetings table has the old 'notes' column
        cursor.execute("PRAGMA table_info(meetings)")
        columns = [column[1] for column in cursor.fetchall()]
        
        # List of new columns to add
        new_columns = {
            'issue_discussed': 'TEXT',
            'corrective_action': 'TEXT',
            'responsible_person': 'TEXT',
            'note_who': 'TEXT',
            'note_when': 'TEXT'
        }
        
        # Add missing columns
        for col_name, col_type in new_columns.items():
            if col_name not in columns:
                cursor.execute(f"ALTER TABLE meetings ADD COLUMN {col_name} {col_type}")
        
        # Remove old 'notes' column if it exists (SQLite doesn't support DROP COLUMN directly)
        # So we'll keep it as is and just not use it
        if 'notes' in columns and 'issue_discussed' in new_columns:
            # If the migration is fresh, we're good. If not, data is preserved.
            pass
        
        conn.commit()
        conn.close()
    
    def _migrate_json_to_db(self):
        """Migrate existing JSON data to SQLite database"""
        try:
            # Check if JSON file exists and has data
            if not self.data_file.exists():
                return
            
            with open(self.data_file, 'r', encoding='utf-8') as f:
                data = json.load(f)
                if not isinstance(data, dict):
                    return
            
            conn = sqlite3.connect(self.db_file)
            cursor = conn.cursor()
            
            # Check if we already migrated (if tables are not empty)
            cursor.execute('SELECT COUNT(*) FROM meetings')
            if cursor.fetchone()[0] > 0:
                conn.close()
                return  # Already migrated
            
            # Migrate meetings
            meetings = data.get('meetings', [])
            for m in meetings:
                try:
                    cursor.execute('''
                        INSERT INTO meetings 
                        (id, title, date_time, duration, attendees, location, notes, status, transcript, minutes_items, created_at)
                        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                    ''', (
                        m.get('id'),
                        m.get('title'),
                        m.get('date_time'),
                        m.get('duration'),
                        m.get('attendees'),
                        m.get('location'),
                        m.get('notes'),
                        m.get('status', 'Not Started'),
                        m.get('transcript'),
                        json.dumps(m.get('minutes_items', [])),
                        m.get('created_at', datetime.now().isoformat())
                    ))
                except Exception as e:
                    print(f"Error migrating meeting: {e}")
            
            # Migrate visits
            visits = data.get('visits', [])
            for v in visits:
                try:
                    cursor.execute('''
                        INSERT INTO visits 
                        (id, company_name, area_manager, branch_location, date_time, purpose, remark, followup_dates, 
                         visitor_name, duration, location, attendees, notes, transcript, status, created_at)
                        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                    ''', (
                        v.get('id'),
                        v.get('company_name'),
                        v.get('area_manager'),
                        v.get('branch_location'),
                        v.get('date_time'),
                        v.get('purpose'),
                        v.get('remark'),
                        v.get('followup_dates'),
                        v.get('visitor_name'),
                        v.get('duration'),
                        v.get('location'),
                        v.get('attendees'),
                        v.get('notes'),
                        v.get('transcript'),
                        v.get('status', 'Completed'),
                        v.get('created_at', datetime.now().isoformat())
                    ))
                except Exception as e:
                    print(f"Error migrating visit: {e}")
            
            conn.commit()
            conn.close()
            print("✅ Successfully migrated JSON data to SQLite!")
        except Exception as e:
            print(f"Error during migration: {e}")

    def load_meetings(self):
        """Load meetings from SQLite database"""
        try:
            conn = sqlite3.connect(self.db_file)
            conn.row_factory = sqlite3.Row
            cursor = conn.cursor()
            cursor.execute('SELECT * FROM meetings ORDER BY date_time')
            rows = cursor.fetchall()
            conn.close()
            
            meetings = []
            for row in rows:
                meeting = {
                    'id': row['id'],
                    'title': row['title'],
                    'date_time': row['date_time'],
                    'duration': row['duration'],
                    'attendees': row['attendees'],
                    'location': row['location'],
                    'issue_discussed': row['issue_discussed'],
                    'corrective_action': row['corrective_action'],
                    'responsible_person': row['responsible_person'],
                    'note_who': row['note_who'],
                    'note_when': row['note_when'],
                    'status': row['status'],
                    'transcript': row['transcript'],
                    'minutes_items': json.loads(row['minutes_items']) if row['minutes_items'] else [],
                    'created_at': row['created_at']
                }
                meetings.append(meeting)
            return meetings
        except Exception as e:
            print(f"Error loading meetings: {e}")
            return []

    def save_meetings(self):
        """Save meetings to SQLite database (handled by add/update operations)"""
        pass

    def add_meeting(self, title, date_time, attendees=None, 
                   location="", issue_discussed="", corrective_action="", 
                   responsible_person="", note_who="", note_when="", 
                   status="Not Started", transcript="", minutes_items=None):
        """Add a meeting to SQLite database"""
        try:
            conn = sqlite3.connect(self.db_file)
            cursor = conn.cursor()
            
            minutes_items_json = json.dumps(minutes_items or [])
            
            cursor.execute('''
                INSERT INTO meetings 
                (title, date_time, attendees, location, issue_discussed, corrective_action, responsible_person, note_who, note_when, status, transcript, minutes_items, created_at)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            ''', (
                title.strip(),
                date_time,
                attendees.strip() if attendees else None,
                location.strip() if location else None,
                issue_discussed.strip() if issue_discussed else None,
                corrective_action.strip() if corrective_action else None,
                responsible_person.strip() if responsible_person else None,
                note_who.strip() if note_who else None,
                note_when.strip() if note_when else None,
                status,
                transcript.strip() if transcript else None,
                minutes_items_json,
                datetime.now().isoformat()
            ))
            
            conn.commit()
            meeting_id = cursor.lastrowid
            conn.close()
            
            # Create organized folder
            meeting_folder = self.root / "meetings" / f"meeting_{meeting_id}"
            meeting_folder.mkdir(parents=True, exist_ok=True)
            (meeting_folder / "notes").mkdir(exist_ok=True)
            (meeting_folder / "recordings").mkdir(exist_ok=True)
            (meeting_folder / "attachments").mkdir(exist_ok=True)
            
            print(f"✅ Meeting #{meeting_id} added successfully!")
            
            # Reload meetings from database
            self.meetings = self.load_meetings()
            
            return {
                'id': meeting_id,
                'title': title.strip(),
                'date_time': date_time,
                'duration': int(duration) if duration else None,
                'attendees': attendees.strip() if attendees else None,
                'location': location.strip() if location else None,
                'notes': notes.strip() if notes else None,
                'status': status,
                'transcript': transcript.strip() if transcript else None,
                'minutes_items': minutes_items or [],
                'created_at': datetime.now().isoformat()
            }
        except Exception as e:
            print(f"Error adding meeting: {e}")
            return None

    def list_meetings(self, show_past=False):
        if not self.meetings:
            print("📭 No meetings found.")
            return

        now = datetime.now()
        print("\n=== 📅 Your Meetings ===\n")
        
        sorted_meetings = sorted(self.meetings, key=lambda x: x['date_time'])
        
        for m in sorted_meetings:
            try:
                dt = datetime.strptime(m['date_time'], "%Y-%m-%d %H:%M")
                if not show_past and dt < now:
                    continue
                    
                status = "✅" if dt > now else "⏰"
                print(f"{status} [{m['id']}] {dt.strftime('%Y-%m-%d %H:%M')} - {m['title']}")
                print(f"    Duration: {m['duration']} min | Location: {m.get('location') or 'N/A'}")
                if m.get('attendees'):
                    print(f"    Attendees: {', '.join(m['attendees'])}")
                print("-" * 70)
            except:
                print(f"[{m['id']}] {m['date_time']} - {m['title']}")

    def search_meetings(self, keyword):
        results = [m for m in self.meetings if 
                  keyword.lower() in m['title'].lower() or 
                  keyword.lower() in m.get('notes', '').lower()]
        
        if results:
            print(f"\n🔍 Found {len(results)} meeting(s) for '{keyword}':\n")
            for m in results:
                print(f"[{m['id']}] {m['date_time']} - {m['title']}")
        else:
            print("❌ No matches found.")
        
        return results

    def update_meeting(self, meeting):
        """Update a meeting in SQLite database"""
        try:
            conn = sqlite3.connect(self.db_file)
            cursor = conn.cursor()
            
            minutes_items_json = json.dumps(meeting.get('minutes_items', []))
            
            cursor.execute('''
                UPDATE meetings 
                SET title=?, date_time=?, attendees=?, location=?, issue_discussed=?, 
                    corrective_action=?, responsible_person=?, note_who=?, note_when=?, 
                    status=?, transcript=?, minutes_items=?
                WHERE id=?
            ''', (
                meeting.get('title', '').strip(),
                meeting.get('date_time', ''),
                meeting.get('attendees', '').strip() if meeting.get('attendees') else None,
                meeting.get('location', '').strip() if meeting.get('location') else None,
                meeting.get('issue_discussed', '').strip() if meeting.get('issue_discussed') else None,
                meeting.get('corrective_action', '').strip() if meeting.get('corrective_action') else None,
                meeting.get('responsible_person', '').strip() if meeting.get('responsible_person') else None,
                meeting.get('note_who', '').strip() if meeting.get('note_who') else None,
                meeting.get('note_when', '').strip() if meeting.get('note_when') else None,
                meeting.get('status', 'Not Started'),
                meeting.get('transcript', '').strip() if meeting.get('transcript') else None,
                minutes_items_json,
                meeting.get('id')
            ))
            
            conn.commit()
            conn.close()
            
            # Reload meetings from database
            self.meetings = self.load_meetings()
            print(f"✅ Meeting #{meeting.get('id')} updated successfully!")
            return True
        except Exception as e:
            print(f"Error updating meeting: {e}")
            return False

    def delete_meeting(self, meeting_id: int):
        """Delete a meeting from SQLite database"""
        try:
            conn = sqlite3.connect(self.db_file)
            cursor = conn.cursor()
            cursor.execute('DELETE FROM meetings WHERE id = ?', (meeting_id,))
            conn.commit()
            conn.close()
            self.meetings = self.load_meetings()
            return True
        except Exception as e:
            print(f"Error deleting meeting: {e}")
            return False

    def get_meeting_folder(self, meeting_id: int):
        folder = self.root / "meetings" / f"meeting_{meeting_id}"
        folder.mkdir(parents=True, exist_ok=True)
        return folder

    # ===== VISITS MANAGEMENT =====
    def load_visits(self):
        """Load visits from SQLite database"""
        try:
            conn = sqlite3.connect(self.db_file)
            conn.row_factory = sqlite3.Row
            cursor = conn.cursor()
            cursor.execute('SELECT * FROM visits ORDER BY date_time')
            rows = cursor.fetchall()
            conn.close()
            
            visits = []
            for row in rows:
                visit = {
                    'id': row['id'],
                    'company_name': row['company_name'],
                    'area_manager': row['area_manager'],
                    'branch_location': row['branch_location'],
                    'date_time': row['date_time'],
                    'purpose': row['purpose'],
                    'remark': row['remark'],
                    'followup_dates': row['followup_dates'],
                    'visitor_name': row['visitor_name'],
                    'duration': row['duration'],
                    'location': row['location'],
                    'attendees': row['attendees'],
                    'notes': row['notes'],
                    'transcript': row['transcript'],
                    'status': row['status'],
                    'created_at': row['created_at']
                }
                visits.append(visit)
            return visits
        except Exception as e:
            print(f"Error loading visits: {e}")
            return []

    def save_visits(self):
        """Save visits to SQLite database (handled by add/update operations)"""
        pass

    def add_visit(self, company_name="", area_manager="", branch_location="", date_time="", purpose="", remark="", followup_dates="", visitor_name="", duration=None, location="", attendees="", notes="", transcript="", status="Completed"):
        """Add a visit to SQLite database"""
        try:
            conn = sqlite3.connect(self.db_file)
            cursor = conn.cursor()
            
            cursor.execute('''
                INSERT INTO visits 
                (company_name, area_manager, branch_location, date_time, purpose, remark, followup_dates, 
                 visitor_name, duration, location, attendees, notes, transcript, status, created_at)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            ''', (
                company_name.strip() if company_name else None,
                area_manager.strip() if area_manager else None,
                branch_location.strip() if branch_location else None,
                date_time,
                purpose.strip() if purpose else None,
                remark.strip() if remark else None,
                followup_dates.strip() if followup_dates else None,
                visitor_name.strip() if visitor_name else None,
                int(duration) if duration else None,
                location.strip() if location else None,
                attendees.strip() if attendees else None,
                notes.strip() if notes else None,
                transcript.strip() if transcript else None,
                status,
                datetime.now().isoformat()
            ))
            
            conn.commit()
            visit_id = cursor.lastrowid
            conn.close()
            
            # Reload visits from database
            self.visits = self.load_visits()
            
            return {
                "id": visit_id,
                "company_name": company_name.strip() if company_name else None,
                "area_manager": area_manager.strip() if area_manager else None,
                "branch_location": branch_location.strip() if branch_location else None,
                "date_time": date_time,
                "purpose": purpose.strip() if purpose else None,
                "remark": remark.strip() if remark else None,
                "followup_dates": followup_dates.strip() if followup_dates else None,
                "visitor_name": visitor_name.strip() if visitor_name else None,
                "duration": int(duration) if duration else None,
                "location": location.strip() if location else None,
                "attendees": attendees.strip() if attendees else None,
                "notes": notes.strip() if notes else None,
                "transcript": transcript.strip() if transcript else None,
                "status": status,
                "created_at": datetime.now().isoformat()
            }
        except Exception as e:
            print(f"Error adding visit: {e}")
            return None

    def get_visits_by_date(self, date_str):
        """Get visits for a specific date"""
        return [v for v in self.visits if v['date_time'].startswith(date_str)]

    def delete_visit(self, visit_id: int):
        """Delete a visit from SQLite database"""
        try:
            conn = sqlite3.connect(self.db_file)
            cursor = conn.cursor()
            cursor.execute('DELETE FROM visits WHERE id = ?', (visit_id,))
            conn.commit()
            conn.close()
            self.visits = self.load_visits()
            return True
        except Exception as e:
            print(f"Error deleting visit: {e}")
            return False