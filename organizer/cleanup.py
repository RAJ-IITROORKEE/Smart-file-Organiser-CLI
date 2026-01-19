from pathlib import Path


def cleanup_empty_folders(directory, dry_run=False):
    """
    Remove empty folders recursively.
    
    Args:
        directory: Path to clean
        dry_run: If True, only show what would be deleted
    """
    base_path = Path(directory)
    
    if not base_path.exists():
        print("❌ Directory does not exist.")
        return
    
    print(f"🧹 Cleaning empty folders in: {base_path}")
    print(f"🧪 Dry Run: {dry_run}\n")
    
    deleted_count = 0
    
    # Recursively find empty directories (bottom-up)
    for folder in sorted(base_path.rglob("*"), key=lambda p: len(p.parts), reverse=True):
        if folder.is_dir():
            try:
                # Check if folder is empty
                if not any(folder.iterdir()):
                    if dry_run:
                        print(f"[DRY RUN] Would delete: {folder}")
                        deleted_count += 1
                    else:
                        print(f"🗑 Deleting: {folder}")
                        folder.rmdir()
                        deleted_count += 1
            except (PermissionError, OSError) as e:
                print(f"⚠ Could not delete {folder}: {e}")
    
    if deleted_count == 0:
        print("✅ No empty folders found!")
    else:
        action = "Would delete" if dry_run else "Deleted"
        print(f"\n✅ {action} {deleted_count} empty folder(s)")
