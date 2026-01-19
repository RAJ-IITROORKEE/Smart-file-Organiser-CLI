from pathlib import Path
import shutil

from organizer.utils import (
    safe_move,
    log_action,
    load_settings,
)
from organizer.modes.extension import ExtensionOrganizer
from organizer.modes.date import DateOrganizer
from organizer.history import save_history, load_history, clear_history


# Register available organization modes here
MODES = {
    "extension": ExtensionOrganizer(),
    "date": DateOrganizer(),
}


def organize_files(directory, mode="extension", dry_run=False):
    """
    Organize files in the given directory based on selected mode.
    """
    base_path = Path(directory)

    if not base_path.exists():
        print("❌ Directory does not exist.")
        return

    settings = load_settings()
    excluded = settings.get("exclude_folders", [])

    organizer = MODES.get(mode)
    if not organizer:
        print("❌ Invalid organization mode.")
        return

    stats = {"scanned": 0, "moved": 0, "skipped": 0}
    moves_history = []

    print(f"📂 Organizing: {base_path}")
    print(f"🧭 Mode: {mode}")
    print(f"🧪 Dry Run: {dry_run}")

    for file in base_path.iterdir():
        if file.is_dir() or file.name in excluded:
            stats["skipped"] += 1
            continue

        stats["scanned"] += 1

        target_folder = organizer.get_target_folder(file)
        target_dir = base_path / target_folder
        target_dir.mkdir(parents=True, exist_ok=True)

        if dry_run:
            print(f"[DRY RUN] {file.name} → {target_folder}/")
        else:
            src, dest = safe_move(file, target_dir)
            log_action(src, dest)
            moves_history.append({"from": src, "to": dest})
            stats["moved"] += 1

    if not dry_run and moves_history:
        save_history(moves_history)

    print_summary(stats)


def undo_last_operation():
    """
    Undo the last file organization operation.
    """
    history = load_history()

    if not history:
        print("❌ No previous operation found to undo.")
        return

    print("↩ Undoing last operation...")

    for move in reversed(history):
        src = Path(move["to"])
        dest = Path(move["from"])

        if not src.exists():
            continue

        dest.parent.mkdir(parents=True, exist_ok=True)
        shutil.move(str(src), str(dest))
        print(f"✔ Restored {dest.name}")

    clear_history()
    print("✅ Undo completed successfully.")


def print_summary(stats):
    """
    Print summary of the organization process.
    """
    print("\n📊 Organization Summary:")
    print(f" - Files Scanned : {stats['scanned']}")
    print(f" - Files Moved   : {stats['moved']}")
    print(f" - Files Skipped : {stats['skipped']}")
