from datetime import datetime
from pathlib import Path
import sys
import os

def validate_datetime(date_str: str) -> bool:
    """Validate datetime format YYYY-MM-DD HH:MM"""
    try:
        datetime.strptime(date_str, "%Y-%m-%d %H:%M")
        return True
    except ValueError:
        return False

def get_project_root() -> Path:
    """Get project root or user AppData directory if running from installed app"""
    # Check if running as PyInstaller bundle (installed app)
    if getattr(sys, 'frozen', False):
        # Running as compiled executable - use AppData directory for data persistence
        app_data = Path(os.environ.get('APPDATA', Path.home() / 'AppData' / 'Roaming'))
        data_dir = app_data / 'Calendar Manager'
        data_dir.mkdir(parents=True, exist_ok=True)
        return data_dir
    else:
        # Running from source - use project directory
        return Path(__file__).parent.parent