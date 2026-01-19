import re
from pathlib import Path
from datetime import datetime, timedelta


def search_files(directory, name=None, extension=None, size_min=None, size_max=None, 
                 modified_days=None, content=None):
    """
    Search for files matching specific criteria.
    
    Args:
        directory: Path to search in
        name: Filename pattern (supports wildcards like *.txt)
        extension: File extension to search for (e.g., .pdf)
        size_min: Minimum file size in MB
        size_max: Maximum file size in MB
        modified_days: Find files modified within last N days
        content: Search for text content within files (text files only)
    """
    base_path = Path(directory)
    
    if not base_path.exists():
        print("❌ Directory does not exist.")
        return
    
    print(f"🔍 Searching in: {base_path}\n")
    
    results = []
    
    # Convert search criteria
    if size_min:
        size_min = size_min * 1024 * 1024  # Convert MB to bytes
    if size_max:
        size_max = size_max * 1024 * 1024
    
    if modified_days:
        cutoff_date = datetime.now() - timedelta(days=modified_days)
    
    # Search through all files
    for file in base_path.rglob("*"):
        if not file.is_file():
            continue
        
        # Check filename pattern
        if name and not file.match(name):
            continue
        
        # Check extension
        if extension and file.suffix.lower() != extension.lower():
            continue
        
        # Check size
        file_size = file.stat().st_size
        if size_min and file_size < size_min:
            continue
        if size_max and file_size > size_max:
            continue
        
        # Check modification time
        if modified_days:
            mod_time = datetime.fromtimestamp(file.stat().st_mtime)
            if mod_time < cutoff_date:
                continue
        
        # Check content (for text files)
        if content:
            try:
                with open(file, 'r', encoding='utf-8', errors='ignore') as f:
                    file_content = f.read()
                    if content.lower() not in file_content.lower():
                        continue
            except:
                continue  # Skip binary files or files that can't be read
        
        results.append(file)
    
    # Display results
    if not results:
        print("❌ No files found matching the criteria.")
        return
    
    print(f"✅ Found {len(results)} file(s):\n")
    
    for file in results:
        size_mb = file.stat().st_size / (1024 * 1024)
        mod_time = datetime.fromtimestamp(file.stat().st_mtime).strftime("%Y-%m-%d %H:%M")
        print(f"📄 {file}")
        print(f"   Size: {size_mb:.2f} MB | Modified: {mod_time}")
        print()
