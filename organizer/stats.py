from pathlib import Path
from collections import defaultdict


def analyze_folder(directory):
    """
    Analyze folder and show statistics about files.
    
    Args:
        directory: Path to analyze
    """
    base_path = Path(directory)
    
    if not base_path.exists():
        print("❌ Directory does not exist.")
        return None
    
    print(f"📊 Analyzing: {base_path}\n")
    
    # Statistics
    total_files = 0
    total_size = 0
    extension_stats = defaultdict(lambda: {"count": 0, "size": 0})
    size_categories = {
        "Tiny (< 100KB)": {"count": 0, "size": 0},
        "Small (100KB - 1MB)": {"count": 0, "size": 0},
        "Medium (1MB - 50MB)": {"count": 0, "size": 0},
        "Large (50MB - 500MB)": {"count": 0, "size": 0},
        "Huge (> 500MB)": {"count": 0, "size": 0}
    }
    
    # Scan all files
    for file in base_path.rglob("*"):
        if file.is_file():
            total_files += 1
            size = file.stat().st_size
            total_size += size
            
            # Track by extension
            ext = file.suffix.lower() or "No Extension"
            extension_stats[ext]["count"] += 1
            extension_stats[ext]["size"] += size
            
            # Track by size category
            size_mb = size / (1024 * 1024)
            if size_mb < 0.1:
                size_categories["Tiny (< 100KB)"]["count"] += 1
                size_categories["Tiny (< 100KB)"]["size"] += size
            elif size_mb < 1:
                size_categories["Small (100KB - 1MB)"]["count"] += 1
                size_categories["Small (100KB - 1MB)"]["size"] += size
            elif size_mb < 50:
                size_categories["Medium (1MB - 50MB)"]["count"] += 1
                size_categories["Medium (1MB - 50MB)"]["size"] += size
            elif size_mb < 500:
                size_categories["Large (50MB - 500MB)"]["count"] += 1
                size_categories["Large (50MB - 500MB)"]["size"] += size
            else:
                size_categories["Huge (> 500MB)"]["count"] += 1
                size_categories["Huge (> 500MB)"]["size"] += size
    
    # Display results
    print("=" * 60)
    print("📈 OVERALL STATISTICS")
    print("=" * 60)
    print(f"Total Files: {total_files:,}")
    print(f"Total Size: {format_size(total_size)}")
    print()
    
    # Extension breakdown
    print("=" * 60)
    print("📁 FILE TYPES (Top 10)")
    print("=" * 60)
    sorted_exts = sorted(
        extension_stats.items(), 
        key=lambda x: x[1]["count"], 
        reverse=True
    )[:10]
    
    for ext, stats in sorted_exts:
        percentage = (stats["count"] / total_files * 100) if total_files > 0 else 0
        print(f"{ext:<15} {stats['count']:>6} files ({percentage:>5.1f}%)  {format_size(stats['size']):>10}")
    print()
    
    # Size breakdown
    print("=" * 60)
    print("💾 SIZE DISTRIBUTION")
    print("=" * 60)
    for category, stats in size_categories.items():
        if stats["count"] > 0:
            percentage = (stats["count"] / total_files * 100) if total_files > 0 else 0
            print(f"{category:<25} {stats['count']:>6} files ({percentage:>5.1f}%)  {format_size(stats['size']):>10}")
    print()
    
    # Largest files
    print("=" * 60)
    print("🔝 LARGEST FILES (Top 10)")
    print("=" * 60)
    all_files = [(f, f.stat().st_size) for f in base_path.rglob("*") if f.is_file()]
    largest_files = sorted(all_files, key=lambda x: x[1], reverse=True)[:10]
    
    for i, (file, size) in enumerate(largest_files, 1):
        print(f"{i:>2}. {format_size(size):>10}  {file.name}")
        print(f"     {file.parent}")
    print()


def format_size(bytes):
    """Format bytes into human-readable size."""
    for unit in ['B', 'KB', 'MB', 'GB', 'TB']:
        if bytes < 1024.0:
            return f"{bytes:.2f} {unit}"
        bytes /= 1024.0
    return f"{bytes:.2f} PB"
