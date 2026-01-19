# 🚀 Smart File Organizer CLI

## 📌 Problem Statement
Over time, folders like **Downloads** or **Desktop** become cluttered with files of different types, making it difficult to find documents and maintain organization. Manually sorting files is repetitive, time-consuming, and error-prone.

The **Smart File Organizer CLI** is a powerful command-line utility that automatically organizes files, finds duplicates, cleans up empty folders, searches files by criteria, and performs bulk renaming operations - all designed to solve real-world file management challenges.

---

## 🎯 Features

### 📂 File Organization
- Organize files by **file extension**, **date**, or **size**
- **Recursive organization** - organize files in nested subdirectories
- **Unpack feature** - flatten organized folders back to root
- Configurable categorization rules using JSON
- **Dry-run mode** to preview changes safely
- Handles duplicate filenames automatically
- Logs all file movements with undo capability

### 🔍 Advanced Search
- Search files by name pattern, extension, size range
- Find files modified within specific time periods
- Search for text content within files
- Display detailed file information

### 🗑️ Duplicate Management
- Find duplicate files using MD5 hash comparison
- Show wasted disk space from duplicates
- Option to automatically delete duplicates (keeping one copy)
- Recursive scanning through subdirectories

### 🧹 Cleanup Tools
- Remove empty folders recursively
- Safe cleanup with dry-run preview
- Automatic bottom-up folder removal
- **Unpack organized files** back to root directory

### ✏️ Bulk Rename
- Rename files using regex patterns
- Add prefix or suffix to multiple files
- Sequential numbering (001, 002, 003...)
- Rename files based on modification date
- Custom date format support

### 📊 Statistics & Analysis
- Analyze folder contents and file distribution
- View file type breakdown with percentages
- Size distribution analysis
- Find largest files quickly
- Total space usage reporting

### 🛡️ Safety Features
- Dry-run mode for all destructive operations
- Automatic duplicate name handling
- Comprehensive error handling
- Detailed operation logs
- Undo capability for organization operations

---

## 🗂 Project Structure


---

## ⚙️ How It Works

### Organization Modes
- **Extension**: Groups files by file type (Images, Documents, Videos, etc.)
- **Date**: Organizes by modification date (Year-Month format)
- **Size**: Categorizes by file size (Small, Medium, Large, Huge)

All operations support dry-run mode for safe previewing before actual execution.

---

## ▶️ Usage Guide

### Prerequisites
- Python 3.x installed on your system

### Commands

#### 1️⃣ Organize Files

**Basic Organization:**
```bash
# Organize files by extension (default)
python main.py organize ./Downloads

# Organize by date
python main.py organize ./Photos --by date

# Organize by size
python main.py organize ./Documents --by size
```

**Organize Nested/Specific Folders:**
```bash
# Organize a specific subfolder directly
python main.py organize ./Downloads/Documents --by date

# Organize files inside sample_folder/Documents
python main.py organize sample_folder/Documents --by extension

# Works with any nested path
python main.py organize ./Projects/2024/Code --by size
```

**Recursive Organization** (organize all subdirectories):
```bash
# Organize entire folder tree recursively
python main.py organize ./Projects --recursive

# Combine recursive with any mode
python main.py organize ./Documents --by date --recursive
```

**Preview Changes (Dry-Run):**
```bash
# Preview without moving files
python main.py organize ./Desktop --dry-run

# Works with any command
python main.py organize ./Downloads --by date --recursive --dry-run
```

#### 2️⃣ Unpack Organized Files
**NEW!** Move all files from subdirectories back to root folder. Perfect for re-organizing with a different method:

```bash
# Unpack all organized files
python main.py unpack ./Downloads
```

Preview unpack operation:
```bash
python main.py unpack ./Downloads --dry-run
```

**Workflow Example - Change Organization Method:**
```bash
# Step 1: Organize by extension
python main.py organize ./Downloads --by extension

# Step 2: Unpack everything back to root
python main.py unpack ./Downloads

# Step 3: Re-organize by date
python main.py organize ./Downloads --by date
```

**Workflow Example - Organize Already Organized Folders:**
```bash
# Already organized by extension, now organize Documents subfolder by date
python main.py organize ./Downloads/Documents --by date

# Organize Images subfolder by size
python main.py organize ./Downloads/Images --by size

# Each subfolder can have different organization
```

#### 3️⃣ Undo Last Operation
Restore files to their original locations:
```bash
python main.py undo
```

#### 4️⃣ Find Duplicate Files
List all duplicate files:
```bash
python main.py duplicates ./Documents
```

Find and delete duplicates (keeps one copy):
```bash
python main.py duplicates ./Downloads --delete
```

#### 5️⃣ Clean Empty Folders
Remove empty folders:
```bash
python main.py cleanup ./Desktop
```

Preview what would be deleted:
```bash
python main.py cleanup ./Downloads --dry-run
```

#### 6️⃣ Analyze Folder Statistics
**NEW!** Get detailed statistics about folder contents:

```bash
python main.py stats ./Downloads
```

Shows:
- Total file count and size
- File type breakdown (top 10)
- Size distribution (Tiny, Small, Medium, Large, Huge)
- Top 10 largest files with locations

#### 7️⃣ Search Files
Search by extension:
```bash
python main.py search ./Documents --extension .pdf
```

Find large files (over 10MB):
```bash
python main.py search ./Downloads --size-min 10
```

Find files modified in last 7 days:
```bash
python main.py search ./Desktop --modified-days 7
```

Search by filename pattern:
```bash
python main.py search ./Projects --name "report*"
```

Search for content within files:
```bash
python main.py search ./Documents --content "budget 2024"
```

Combine multiple criteria:
```bash
python main.py search ./Downloads --extension .pdf --size-min 5 --size-max 50
```

#### 8️⃣ Bulk Rename Files
Add prefix to all files:
```bash
python main.py rename ./Photos --prefix "vacation_"
```

Add suffix to filenames:
```bash
python main.py rename ./Documents --suffix "_backup"
```

Add sequential numbers:
```bash
python main.py rename ./Images --sequential
```

Find and replace in filenames:
```bash
python main.py rename ./Files --pattern "old_name" --replacement "new_name"
```

Rename by modification date:
```bash
python main.py rename ./Photos --by-date
```

Custom date format:
```bash
python main.py rename ./Photos --by-date --date-format "%Y%m%d"
```

Preview renaming (dry-run):
```bash
python main.py rename ./Files --prefix "new_" --dry-run
```

---

## � Complete Command Reference

### All Available Commands
```bash
python main.py organize <path> [--by {extension,date,size}] [--recursive] [--dry-run]
python main.py undo
python main.py unpack <path> [--dry-run]
python main.py duplicates <path> [--delete]
python main.py cleanup <path> [--dry-run]
python main.py search <path> [--name] [--extension] [--size-min] [--size-max] [--modified-days] [--content]
python main.py rename <path> [--prefix] [--suffix] [--pattern] [--replacement] [--sequential] [--by-date] [--date-format] [--dry-run]
python main.py stats <path>
```

### Quick Reference Table

| Command | Purpose | Key Options |
|---------|---------|-------------|
| `organize` | Sort files into folders | `--by`, `--recursive`, `--dry-run` |
| `unpack` | Flatten folders to root | `--dry-run` |
| `undo` | Reverse last organize | None |
| `duplicates` | Find duplicate files | `--delete` |
| `cleanup` | Remove empty folders | `--dry-run` |
| `search` | Find files by criteria | `--name`, `--extension`, `--size-min`, `--size-max`, `--modified-days`, `--content` |
| `rename` | Bulk rename files | `--prefix`, `--suffix`, `--sequential`, `--by-date`, `--pattern`, `--replacement`, `--dry-run` |
| `stats` | Analyze folder contents | None |

---

## �📖 Real-World Use Cases

### 🎓 Student Organization
```bash
# Organize messy Downloads folder
python main.py organize ~/Downloads --by extension

# Find duplicate assignments
python main.py duplicates ~/Documents/School --delete

# Clean up empty project folders
python main.py cleanup ~/Projects

# Analyze what's taking up space
python main.py stats ~/Downloads
```

### 📸 Photo Management
```bash
# Organize photos by date
python main.py organize ~/Photos --by date

# Rename photos by date taken
python main.py rename ~/Photos --by-date --date-format "%Y-%m-%d"

# Find duplicate photos
python main.py duplicates ~/Photos

# Re-organize: unpack and organize by size
python main.py unpack ~/Photos
python main.py organize ~/Photos --by size
```

### 💼 Professional Workflow
```bash
# Organize project files recursively
python main.py organize ~/Projects --by extension --recursive

# Find large files taking up space
python main.py search ~/Documents --size-min 100

# Bulk rename reports with sequential numbering
python main.py rename ~/Reports --prefix "Q1_" --sequential

# Find files from last week
python main.py search ~/Work --modified-days 7
```

### 🧹 System Cleanup
```bash
# Find all large video files
python main.py search C:/ --extension .mp4 --size-min 500

# Clean empty folders recursively
python main.py cleanup ~/Downloads

# Find and remove duplicate files
python main.py duplicates ~/ --delete

# Analyze disk usage
python main.py stats C:/Users/YourName
```

### 🔄 Re-organization Workflow
```bash
# Scenario: Files organized by extension, now need by date

# Step 1: Check current state
python main.py stats ./Documents

# Step 2: Unpack organized folders
python main.py unpack ./Documents

# Step 3: Re-organize by date
python main.py organize ./Documents --by date

# Step 4: Verify changes
python main.py stats ./Documents
```

### 📁 Nested Folder Organization
```bash
# Organize files in all subdirectories
python main.py organize ./Projects --recursive

# Example structure:
# Projects/
#   ├── ProjectA/
#   │   ├── Code/        (organized files)
#   │   └── Documents/   (organized files)
#   └── ProjectB/
#       ├── Images/      (organized files)
#       └── Videos/      (organized files)
```
python main.py cleanup ~/Projects
```

### 📸 Photo Management
```bash
# Organize photos by date
python main.py organize ~/Photos --by date

# Rename photos by date taken
python main.py rename ~/Photos --by-date --date-format "%Y-%m-%d"

# Find duplicate photos
python main.py duplicates ~/Photos
```

### 💼 Professional Workflow
```bash
# Find large files taking up space
python main.py search ~/Documents --size-min 100

# Organize project files
python main.py organize ~/Projects --by extension

# Bulk rename reports
python main.py rename ~/Reports --prefix "Q1_" --sequential

# Find files from last week
python main.py search ~/Work --modified-days 7
```

### 🧹 System Cleanup
```bash
# Find all video files
python main.py search / --extension .mp4 --size-min 500

# Clean empty folders recursively
python main.py cleanup ~/Downloads

# Find duplicate files wasting space
python main.py duplicates ~/ --delete
```

---

## 🔧 Configuration

### rules.json
Define custom file categorization rules:
```json
{
  "Images": [".jpg", ".jpeg", ".png", ".gif", ".bmp", ".svg"],
  "Documents": [".pdf", ".docx", ".txt", ".xlsx", ".pptx"],
  "Videos": [".mp4", ".mkv", ".avi", ".mov"],
  "Music": [".mp3", ".wav", ".flac"],
  "Archives": [".zip", ".rar", ".7z", ".tar"],
  "Code": [".py", ".java", ".cpp", ".js", ".html"]
}
```

### settings.json
Configure application behavior:
```json
{
  "exclude_folders": [".git", "node_modules", "__pycache__"]
}
```

---

## 📊 Example Output

```
🔍 Scanning for duplicates in: ./Downloads

📊 Found 5 duplicate file(s) in 2 group(s)

🔗 Duplicate group (Size: 2.45 MB):
   ✓ (Keep) ./Downloads/photo1.jpg
     ./Downloads/photo1_copy.jpg
     ./Downloads/photo1_backup.jpg

💾 Total wasted space: 4.90 MB
✅ Deleted 3 duplicate file(s)
```

---

## � Complete Command Reference

### All Available Commands

```bash
# Show all available commands
python main.py --help

# Get help for specific command
python main.py organize --help
python main.py search --help
python main.py rename --help
```

### Command Syntax Summary

| Command | Description | Key Options |
|---------|-------------|-------------|
| `organize <path>` | Organize files in directory | `--by extension/date/size`<br>`--recursive`<br>`--dry-run` |
| `unpack <path>` | Move files from subfolders to root | `--dry-run` |
| `undo` | Undo last organize operation | None |
| `duplicates <path>` | Find/delete duplicate files | `--delete` |
| `cleanup <path>` | Remove empty folders | `--dry-run` |
| `search <path>` | Search for files by criteria | `--name` `--extension`<br>`--size-min` `--size-max`<br>`--modified-days` `--content` |
| `rename <path>` | Bulk rename files | `--prefix` `--suffix`<br>`--pattern` `--replacement`<br>`--sequential` `--by-date`<br>`--dry-run` |
| `stats <path>` | Analyze folder statistics | None |

### Quick Examples

```bash
# Organize any folder (root or nested)
python main.py organize ./Downloads
python main.py organize ./Downloads/Documents --by date
python main.py organize sample_folder/Images --by size

# Reorganize workflow
python main.py organize ./folder --by extension  # First organization
python main.py unpack ./folder                   # Unpack to root
python main.py organize ./folder --by date       # Re-organize differently

# Organize nested subfolder after main organization
python main.py organize ./Downloads/Documents --by date

# Search and organize
python main.py search ./Downloads --size-min 100  # Find large files
python main.py organize ./Downloads --by size     # Organize by size

# Complete cleanup workflow
python main.py duplicates ./Downloads --delete    # Remove duplicates
python main.py organize ./Downloads              # Organize remaining
python main.py cleanup ./Downloads               # Remove empty folders
```

---

## �🛠️ Technical Details

### Technologies
- **Python 3.x**: Core programming language
- **argparse**: Command-line argument parsing
- **pathlib**: Modern file path handling
- **hashlib**: MD5 hashing for duplicate detection
- **logging**: Operation logging
- **json**: Configuration management

### Architecture
- **Modular design**: Separate modules for each feature
- **Mode-based organization**: Extensible organizer modes
- **Safe operations**: Atomic file operations with rollback
- **History tracking**: JSON-based operation history

---

## 🤝 Contributing
Feel free to submit issues, fork the repository, and create pull requests for any improvements.

---

## 📝 License
MIT License - Free to use and modify

---

## 🎉 Happy Organizing!
Keep your files tidy and save hours of manual work with Smart File Organizer CLI!




# Show help and available options
python main.py --help


# Organize files in a folder by extension (default)
python main.py sample_folder


# Organize files by extension explicitly
python main.py sample_folder --by extension


# Organize files by date (Year/Month folders)
python main.py sample_folder --by date


# Preview changes without moving files (safe mode)
python main.py sample_folder --dry-run


# Preview date-based organization
python main.py sample_folder --by date --dry-run


# Undo the last organize operation
python main.py --undo
