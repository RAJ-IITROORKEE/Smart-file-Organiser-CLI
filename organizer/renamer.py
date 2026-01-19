import re
from pathlib import Path
from datetime import datetime


def bulk_rename(directory, pattern, replacement=None, prefix=None, suffix=None, 
                sequential=False, dry_run=False):
    """
    Bulk rename files based on various patterns.
    
    Args:
        directory: Path containing files to rename
        pattern: Regex pattern to match filenames
        replacement: Replacement text for pattern match
        prefix: Add prefix to all filenames
        suffix: Add suffix to all filenames (before extension)
        sequential: Add sequential numbers (001, 002, etc.)
        dry_run: Preview changes without renaming
    """
    base_path = Path(directory)
    
    if not base_path.exists():
        print("❌ Directory does not exist.")
        return
    
    print(f"✏️ Bulk renaming in: {base_path}")
    print(f"🧪 Dry Run: {dry_run}\n")
    
    files = [f for f in base_path.iterdir() if f.is_file()]
    
    if not files:
        print("❌ No files found in directory.")
        return
    
    renamed_count = 0
    
    for i, file in enumerate(files, start=1):
        old_name = file.stem
        extension = file.suffix
        new_name = old_name
        
        # Apply pattern replacement
        if pattern and replacement is not None:
            new_name = re.sub(pattern, replacement, new_name)
        
        # Add prefix
        if prefix:
            new_name = prefix + new_name
        
        # Add suffix
        if suffix:
            new_name = new_name + suffix
        
        # Add sequential numbering
        if sequential:
            new_name = f"{new_name}_{i:03d}"
        
        # Skip if name hasn't changed
        if new_name == old_name:
            continue
        
        new_path = file.parent / (new_name + extension)
        
        # Handle duplicate names
        counter = 1
        while new_path.exists() and new_path != file:
            new_path = file.parent / f"{new_name}_{counter}{extension}"
            counter += 1
        
        if dry_run:
            print(f"[DRY RUN] {file.name} → {new_path.name}")
            renamed_count += 1
        else:
            try:
                file.rename(new_path)
                print(f"✔ {file.name} → {new_path.name}")
                renamed_count += 1
            except (PermissionError, OSError) as e:
                print(f"⚠ Failed to rename {file.name}: {e}")
    
    if renamed_count == 0:
        print("✅ No files needed renaming.")
    else:
        action = "Would rename" if dry_run else "Renamed"
        print(f"\n✅ {action} {renamed_count} file(s)")


def rename_by_date(directory, date_format="%Y-%m-%d", dry_run=False):
    """
    Rename files based on their modification date.
    
    Args:
        directory: Path containing files to rename
        date_format: Date format string (e.g., %Y-%m-%d for 2024-01-15)
        dry_run: Preview changes without renaming
    """
    base_path = Path(directory)
    
    if not base_path.exists():
        print("❌ Directory does not exist.")
        return
    
    print(f"📅 Renaming by date in: {base_path}")
    print(f"🧪 Dry Run: {dry_run}\n")
    
    files = [f for f in base_path.iterdir() if f.is_file()]
    renamed_count = 0
    
    for file in files:
        mod_time = datetime.fromtimestamp(file.stat().st_mtime)
        date_str = mod_time.strftime(date_format)
        
        extension = file.suffix
        new_name = f"{date_str}_{file.stem}"
        new_path = file.parent / (new_name + extension)
        
        # Handle duplicates
        counter = 1
        while new_path.exists() and new_path != file:
            new_path = file.parent / f"{date_str}_{file.stem}_{counter}{extension}"
            counter += 1
        
        if dry_run:
            print(f"[DRY RUN] {file.name} → {new_path.name}")
            renamed_count += 1
        else:
            try:
                file.rename(new_path)
                print(f"✔ {file.name} → {new_path.name}")
                renamed_count += 1
            except (PermissionError, OSError) as e:
                print(f"⚠ Failed to rename {file.name}: {e}")
    
    action = "Would rename" if dry_run else "Renamed"
    print(f"\n✅ {action} {renamed_count} file(s)")
