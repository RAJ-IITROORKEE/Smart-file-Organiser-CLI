# 🚀 Smart File Organizer - Quick Reference

## 📋 Command Cheat Sheet

### Organize Files
```bash
# By extension (default)
python main.py organize ./folder

# By date
python main.py organize ./folder --by date

# By size
python main.py organize ./folder --by size

# Organize specific nested folder
python main.py organize ./Downloads/Documents --by date
python main.py organize sample_folder/Images --by size

# Recursive (organize all subdirectories)
python main.py organize ./folder --recursive

# Preview without changes
python main.py organize ./folder --dry-run
```

### Unpack Files (NEW!)
```bash
# Move all files back to root
python main.py unpack ./folder

# Preview unpack
python main.py unpack ./folder --dry-run
```

### Undo Operation
```bash
python main.py undo
```

### Find Duplicates
```bash
# List duplicates
python main.py duplicates ./folder

# Delete duplicates (keep one copy)
python main.py duplicates ./folder --delete
```

### Cleanup Empty Folders
```bash
# Remove empty folders
python main.py cleanup ./folder

# Preview only
python main.py cleanup ./folder --dry-run
```

### Search Files
```bash
# By extension
python main.py search ./folder --extension .pdf

# By size range (in MB)
python main.py search ./folder --size-min 10 --size-max 100

# Modified within days
python main.py search ./folder --modified-days 7

# By filename pattern
python main.py search ./folder --name "report*"

# By content
python main.py search ./folder --content "important"

# Combine criteria
python main.py search ./folder --extension .pdf --size-min 5 --modified-days 30
```

### Bulk Rename
```bash
# Add prefix
python main.py rename ./folder --prefix "backup_"

# Add suffix
python main.py rename ./folder --suffix "_old"

# Sequential numbering
python main.py rename ./folder --sequential

# Pattern replacement
python main.py rename ./folder --pattern "old" --replacement "new"

# Rename by date
python main.py rename ./folder --by-date

# Custom date format
python main.py rename ./folder --by-date --date-format "%Y%m%d_%H%M"

# Preview changes
python main.py rename ./folder --prefix "new_" --dry-run
```

## 💡 Common Scenarios

### Clean Downloads Folder
```bash
# 1. Find and remove duplicates
python main.py duplicates ~/Downloads --delete

# 2. Organize by type
python main.py organize ~/Downloads --by extension

# 3. Remove empty folders
python main.py cleanup ~/Downloads
```

### Manage Photos
```bash
# 1. Find duplicate photos
python main.py duplicates ~/Photos

# 2. Organize by date
python main.py organize ~/Photos --by date

# 3. Rename by date taken
python main.py rename ~/Photos --by-date --date-format "%Y-%m-%d"
```

### Re-organize Workflow
```bash
# Change organization method
# 1. Organize by extension first
python main.py organize ./Downloads --by extension

# 2. Unpack to root
python main.py unpack ./Downloads

# 3. Re-organize by date
python main.py organize ./Downloads --by date
```

### Organize Nested Folders Separately
```bash
# Main folder organized by extension
python main.py organize ./Downloads --by extension

# Now organize Documents subfolder by date
python main.py organize ./Downloads/Documents --by date

# And organize Images subfolder by size
python main.py organize ./Downloads/Images --by size
```

### Free Disk Space
```bash
# 1. Find large files (>500MB)
python main.py search ./ --size-min 500

# 2. Find old files (>365 days)
python main.py search ./ --modified-days 365

# 3. Find duplicate files
python main.py duplicates ./ --delete
```

### Organize Project Files
```bash
# 1. Organize by extension
python main.py organize ./project --by extension

# 2. Add project prefix to files
python main.py rename ./project --prefix "ProjectX_"

# 3. Find specific code files
python main.py search ./project --extension .py
```

## ⚠️ Safety Tips

1. **Always use --dry-run first** before destructive operations
2. **Test on a copy** of important folders first
3. **Use undo** if organization didn't work as expected
4. **Backup critical data** before bulk operations
5. **Review duplicates** before using --delete

## 🎯 Pro Tips

- Combine search criteria for precise results
- Use sequential numbering for better file ordering
- Organize by date for time-based projects
- Use size organization to find space hogs quickly
- Regular cleanup prevents clutter buildup

## 📞 Getting Help

```bash
# Main help
python main.py --help

# Command-specific help
python main.py organize --help
python main.py search --help
python main.py rename --help
python main.py duplicates --help
python main.py cleanup --help
```
