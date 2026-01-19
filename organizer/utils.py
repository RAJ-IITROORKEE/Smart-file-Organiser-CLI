import os
import json
import shutil
import logging
from pathlib import Path

# -------------------------------
# Logging setup
# -------------------------------

LOG_DIR = Path("logs")
LOG_FILE = LOG_DIR / "organizer.log"

LOG_DIR.mkdir(exist_ok=True)

logging.basicConfig(
    filename=LOG_FILE,
    level=logging.INFO,
    format="%(asctime)s - %(message)s"
)

# -------------------------------
# Settings loader
# -------------------------------

SETTINGS_FILE = Path("config/settings.json")

def load_settings():
    """
    Load application settings from config file.
    """
    if not SETTINGS_FILE.exists():
        return {}

    with open(SETTINGS_FILE, "r") as f:
        return json.load(f)

# -------------------------------
# File utilities
# -------------------------------

def safe_move(src, dest_dir):
    """
    Safely move a file to destination directory.
    Handles duplicate filenames.
    Returns original and new path.
    """
    src = Path(src).resolve()
    dest_dir = Path(dest_dir)

    filename = src.name
    dest_path = dest_dir / filename

    counter = 1
    while dest_path.exists():
        name = src.stem
        ext = src.suffix
        dest_path = dest_dir / f"{name}_{counter}{ext}"
        counter += 1

    shutil.move(str(src), str(dest_path))
    return str(src), str(dest_path)

def log_action(src, dest):
    """
    Log file movement.
    """
    logging.info(f"Moved {src} → {dest}")
