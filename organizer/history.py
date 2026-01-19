import json
from pathlib import Path

HISTORY_FILE = Path("logs/history.json")

def save_history(moves):
    """
    Save list of file move operations.
    """
    HISTORY_FILE.parent.mkdir(exist_ok=True)
    with open(HISTORY_FILE, "w") as f:
        json.dump(moves, f, indent=2)

def load_history():
    """
    Load last file move operations.
    """
    if not HISTORY_FILE.exists():
        return []
    with open(HISTORY_FILE, "r") as f:
        return json.load(f)

def clear_history():
    if HISTORY_FILE.exists():
        HISTORY_FILE.unlink()
