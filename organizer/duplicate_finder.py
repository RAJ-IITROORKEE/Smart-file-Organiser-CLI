import hashlib
from pathlib import Path
from collections import defaultdict


def calculate_file_hash(file_path):
    """Calculate MD5 hash of a file."""
    hash_md5 = hashlib.md5()
    with open(file_path, "rb") as f:
        for chunk in iter(lambda: f.read(4096), b""):
            hash_md5.update(chunk)
    return hash_md5.hexdigest()


def find_duplicates(directory, action="list"):
    """
    Find duplicate files in a directory.
    
    Args:
        directory: Path to search for duplicates
        action: 'list' (show duplicates) or 'delete' (remove duplicates keeping one)
    """
    base_path = Path(directory)
    
    if not base_path.exists():
        print("❌ Directory does not exist.")
        return
    
    print(f"🔍 Scanning for duplicates in: {base_path}")
    
    # Dictionary to store file hashes
    hash_map = defaultdict(list)
    
    # Scan all files
    for file in base_path.rglob("*"):
        if file.is_file():
            try:
                file_hash = calculate_file_hash(file)
                hash_map[file_hash].append(file)
            except (PermissionError, OSError) as e:
                print(f"⚠ Skipped {file.name}: {e}")
    
    # Find duplicates
    duplicates = {k: v for k, v in hash_map.items() if len(v) > 1}
    
    if not duplicates:
        print("✅ No duplicate files found!")
        return
    
    total_duplicates = sum(len(files) - 1 for files in duplicates.values())
    total_wasted_space = 0
    
    print(f"\n📊 Found {total_duplicates} duplicate file(s) in {len(duplicates)} group(s)\n")
    
    for file_hash, files in duplicates.items():
        file_size = files[0].stat().st_size
        wasted = file_size * (len(files) - 1)
        total_wasted_space += wasted
        
        print(f"🔗 Duplicate group (Size: {format_size(file_size)}):")
        for i, file in enumerate(files):
            if action == "delete" and i > 0:
                print(f"   🗑 Deleting: {file}")
                file.unlink()
            else:
                marker = "✓ (Keep)" if i == 0 else "  "
                print(f"   {marker} {file}")
        print()
    
    print(f"💾 Total wasted space: {format_size(total_wasted_space)}")
    
    if action == "delete":
        print(f"✅ Deleted {total_duplicates} duplicate file(s)")


def format_size(bytes):
    """Format bytes into human-readable size."""
    for unit in ['B', 'KB', 'MB', 'GB', 'TB']:
        if bytes < 1024.0:
            return f"{bytes:.2f} {unit}"
        bytes /= 1024.0
    return f"{bytes:.2f} PB"
