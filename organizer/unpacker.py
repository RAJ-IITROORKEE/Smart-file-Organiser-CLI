from pathlib import Path
import shutil


def unpack_files(directory, dry_run=False):
    """
    Move all files from subdirectories back to the root directory.
    This allows re-organizing files using a different method.
    
    Args:
        directory: Root directory to unpack
        dry_run: Preview changes without moving files
    """
    base_path = Path(directory)
    
    if not base_path.exists():
        print("❌ Directory does not exist.")
        return
    
    print(f"📦 Unpacking files from: {base_path}")
    print(f"🧪 Dry Run: {dry_run}\n")
    
    moved_count = 0
    folders_to_delete = []
    
    # Find all files in subdirectories
    for item in base_path.rglob("*"):
        # Skip if it's the root directory or not a file
        if item == base_path or not item.is_file():
            continue
        
        # Skip if file is already in root directory
        if item.parent == base_path:
            continue
        
        # Calculate destination path
        dest_path = base_path / item.name
        
        # Handle duplicate filenames
        counter = 1
        original_dest = dest_path
        while dest_path.exists():
            dest_path = base_path / f"{item.stem}_{counter}{item.suffix}"
            counter += 1
        
        if dry_run:
            print(f"[DRY RUN] {item.relative_to(base_path)} → {dest_path.name}")
            moved_count += 1
        else:
            try:
                shutil.move(str(item), str(dest_path))
                print(f"✔ Moved: {item.relative_to(base_path)} → {dest_path.name}")
                moved_count += 1
                
                # Track parent folder for deletion
                parent = item.parent
                if parent not in folders_to_delete and parent != base_path:
                    folders_to_delete.append(parent)
                    
            except (PermissionError, OSError) as e:
                print(f"⚠ Failed to move {item.name}: {e}")
    
    if moved_count == 0:
        print("✅ No files found in subdirectories to unpack.")
        return
    
    # Clean up empty folders
    if not dry_run:
        print(f"\n🧹 Cleaning up empty folders...")
        deleted_folders = 0
        
        # Sort by depth (deepest first) to handle nested folders
        for folder in sorted(folders_to_delete, key=lambda p: len(p.parts), reverse=True):
            try:
                # Check if folder is now empty
                if folder.exists() and not any(folder.iterdir()):
                    folder.rmdir()
                    print(f"🗑 Deleted: {folder.relative_to(base_path)}")
                    deleted_folders += 1
            except (PermissionError, OSError) as e:
                print(f"⚠ Could not delete {folder.name}: {e}")
        
        print(f"\n✅ Unpacked {moved_count} file(s)")
        print(f"✅ Deleted {deleted_folders} empty folder(s)")
    else:
        print(f"\n✅ Would unpack {moved_count} file(s)")
