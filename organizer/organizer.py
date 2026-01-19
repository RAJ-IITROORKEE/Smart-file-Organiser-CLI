from pathlib import Path
import shutil

from organizer.utils import (
    safe_move,
    log_action,
    load_settings,
)
from organizer.modes.extension import ExtensionOrganizer
from organizer.modes.date import DateOrganizer
from organizer.modes.size import SizeOrganizer
from organizer.history import save_history, load_history, clear_history


# Register available organization modes here
MODES = {
    "extension": ExtensionOrganizer(),
    "date": DateOrganizer(),
    "size": SizeOrganizer(),
}


def organize_files(directory, mode="extension", dry_run=False, recursive=False):
    """
    Organize files in the given directory based on selected mode.
    
    Args:
        directory: Path to organize
        mode: Organization mode (extension, date, size)
        dry_run: Preview changes without moving files
        recursive: Organize files in subdirectories as well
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
    print(f"🔄 Recursive: {recursive}")
    print(f"🧪 Dry Run: {dry_run}\n")

    # Collect files to organize
    if recursive:
        files_to_organize = []
        for file in base_path.rglob("*"):
            if file.is_file():
                # Skip excluded folders
                skip = False
                for excluded_name in excluded:
                    if excluded_name in file.parts:
                        skip = True
                        break
                if not skip:
                    files_to_organize.append(file)
    else:
        files_to_organize = [f for f in base_path.iterdir() if f.is_file()]

    # Organize files
    for file in files_to_organize:
        stats["scanned"] += 1

        # Determine target based on file's current directory
        if recursive and file.parent != base_path:
            current_dir = file.parent
            target_folder = organizer.get_target_folder(file)
            target_dir = current_dir / target_folder
        else:
            target_folder = organizer.get_target_folder(file)
            target_dir = base_path / target_folder
        
        target_dir.mkdir(parents=True, exist_ok=True)

        # Skip if already in target folder
        if file.parent == target_dir:
            stats["skipped"] += 1
            continue

        if dry_run:
            relative_path = file.relative_to(base_path) if recursive else file.name
            print(f"[DRY RUN] {relative_path} → {target_dir.relative_to(base_path)}/")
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
