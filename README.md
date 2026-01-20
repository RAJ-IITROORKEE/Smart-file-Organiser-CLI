# 🚀 Smart File Organizer CLI

## 📌 Problem Statement

### The Challenge
Over time, folders like **Downloads**, **Desktop**, or **Documents** become cluttered with hundreds of files of different types, making it extremely difficult to:
- Find specific documents when needed
- Identify duplicate files wasting disk space
- Maintain organized folder structures
- Manage files efficiently across nested directories

**Manual file organization** is:
- ⏰ **Time-consuming** - Sorting hundreds of files takes hours
- 🔄 **Repetitive** - Same task done over and over
- ❌ **Error-prone** - Easy to move wrong files or lose track
- 😓 **Tedious** - Boring work that nobody enjoys

### The Solution
The **Smart File Organizer CLI** is a comprehensive command-line utility that solves all these file management challenges with powerful automation:
- 🗂️ **Automatic organization** by type, date, or size
- 🔍 **Intelligent search** with multiple criteria
- 🗑️ **Duplicate detection** and removal
- 🧹 **Cleanup tools** for empty folders
- ✏️ **Bulk operations** for renaming hundreds of files
- 📊 **Analytics** to understand your file distribution
- 🔄 **Flexible workflows** - organize, unpack, and reorganize as needed

---

## 🎯 Key Features

### 📂 File Organization
- **3 Organization Modes**: by extension, date, or size
- **Recursive organization**: organize entire folder trees including subdirectories
- **Nested folder support**: organize specific subfolders (e.g., `Downloads/Documents`)
- **Unpack feature**: flatten organized folders back to root for re-organization
- **Configurable rules**: customize file categorization via JSON
- **Smart duplicate handling**: automatic name collision resolution
- **Undo capability**: restore files to original locations

### 🔍 Advanced Search
- Search by filename patterns 
- Filter by file extension
- Size range filtering (min/max in MB)
- Modified date filtering (last N days)
- Content search within text files
- Combined criteria for precise results

### 🗑️ Duplicate Management
- MD5 hash-based detection (100% accurate)
- Shows wasted disk space
- Optional automatic deletion (keeps one copy)
- Recursive scanning through all subdirectories

### 🧹 Cleanup Tools
- Remove empty folders recursively
- Unpack/flatten organized directories
- Safe dry-run preview mode

### ✏️ Bulk Rename
- Regex pattern find & replace
- Add prefix/suffix to filenames
- Sequential numbering (001, 002, 003...)
- Rename by modification date with custom formats
- Preview all changes before applying

### 📊 Statistics & Analysis
- Total files and size analysis
- File type distribution (top 10)
- Size category breakdown
- Largest files identification
- Percentage-based reporting

---

## 🛠️ Technologies Used

### Core Libraries
- **Python 3.x** - Core programming language
- **pathlib** - Modern file path handling and operations
- **shutil** - High-level file operations
- **hashlib** - MD5 hashing for duplicate detection
- **argparse** - CLI argument parsing
- **json** - Configuration management
- **logging** - Operation history and debugging
- **re** - Regular expressions for pattern matching
- **datetime** - Date-based operations and formatting
- **collections** - Data structure utilities (defaultdict)

### Python Standard Library Only
This project uses **only Python standard library** - no external dependencies required! This ensures:
- ✅ Easy installation
- ✅ No dependency conflicts
- ✅ Works on any Python 3.x installation
- ✅ Lightweight and portable

---

## 📋 Installation & Setup

### Prerequisites
- Python 3.6 or higher installed on your system

### Installation
```bash
# Clone the repository
git clone https://github.com/RAJ-IITROORKEE/Smart-file-Organiser-CLI.git

# Navigate to project directory
cd smart-file-organizer

# Ready to use! No additional installations needed
python main.py --help
```

---

## 🚀 How to Run

### View All Commands
```bash
python main.py --help
```

### Basic Usage Pattern
```bash
python main.py <command> <path> [options]
```

---

## 📖 Complete Command Reference

### 1️⃣ ORGANIZE - Organize Files

**Syntax:**
```bash
python main.py organize <directory> [--by MODE] [--recursive] [--dry-run]
```

**Options:**
- `--by` : Organization mode (`extension`, `date`, `size`) - default: `extension`
- `--recursive` : Organize files in all subdirectories
- `--dry-run` : Preview changes without moving files

**Examples:**
```bash
# Organize by file type (default)
python main.py organize ./Downloads

# Organize by modification date
python main.py organize ./Photos --by date

# Organize by file size
python main.py organize ./Documents --by size

# Organize specific nested folder
python main.py organize ./Downloads/Documents --by extension

# Organize entire folder tree recursively
python main.py organize ./Projects --recursive

# Preview changes without moving files
python main.py organize ./Desktop --dry-run
```

**What it does:**
- **Extension mode**: Creates folders like `Images/`, `Documents/`, `Videos/` based on file extensions
- **Date mode**: Creates folders like `2026/January/` based on modification date
- **Size mode**: Creates folders like `Small (< 1MB)/`, `Medium (1-50MB)/` based on file size

---

### 2️⃣ UNPACK - Flatten Organized Folders

**Syntax:**
```bash
python main.py unpack <directory> [--dry-run]
```

**Options:**
- `--dry-run` : Preview changes without moving files

**Examples:**
```bash
# Unpack all files back to root folder
python main.py unpack ./Downloads

# Preview what would be unpacked
python main.py unpack ./Projects --dry-run
```

**What it does:**
- Moves ALL files from subdirectories back to the root folder
- Deletes empty folders after unpacking
- Perfect for re-organizing with a different method

**Common Workflow:**
```bash
# Organized by extension, want to reorganize by date
python main.py organize ./Photos --by extension    # First organization
python main.py unpack ./Photos                      # Flatten back
python main.py organize ./Photos --by date          # Reorganize by date
```

---

### 3️⃣ UNDO - Undo Last Organization

**Syntax:**
```bash
python main.py undo
```

**Examples:**
```bash
# Restore files to their original locations
python main.py undo
```

**What it does:**
- Restores files moved by the last `organize` command
- Uses history stored in `logs/history.json`
- Only works for the most recent organize operation

---

### 4️⃣ DUPLICATES - Find & Remove Duplicate Files

**Syntax:**
```bash
python main.py duplicates <directory> [--delete]
```

**Options:**
- `--delete` : Automatically delete duplicates (keeps one copy)

**Examples:**
```bash
# List all duplicate files
python main.py duplicates ./Documents

# Find and delete duplicates (keeps one copy)
python main.py duplicates ./Downloads --delete
```

**What it does:**
- Scans all files recursively
- Uses MD5 hash comparison (100% accurate)
- Groups duplicates together
- Shows wasted disk space
- Optionally deletes duplicates while keeping one copy

---

### 5️⃣ CLEANUP - Remove Empty Folders

**Syntax:**
```bash
python main.py cleanup <directory> [--dry-run]
```

**Options:**
- `--dry-run` : Preview what would be deleted

**Examples:**
```bash
# Remove all empty folders
python main.py cleanup ./Downloads

# Preview which folders would be deleted
python main.py cleanup ./Projects --dry-run
```

**What it does:**
- Recursively finds and removes empty directories
- Bottom-up deletion (deepest folders first)
- Safe for nested folder structures

---

### 6️⃣ SEARCH - Find Files by Criteria

**Syntax:**
```bash
python main.py search <directory> [--name PATTERN] [--extension EXT] 
                      [--size-min MB] [--size-max MB] 
                      [--modified-days N] [--content TEXT]
```

**Options:**
- `--name` : Filename pattern (supports wildcards like `*.txt`, `report*`)
- `--extension` : File extension (e.g., `.pdf`, `.jpg`)
- `--size-min` : Minimum file size in MB
- `--size-max` : Maximum file size in MB
- `--modified-days` : Files modified within last N days
- `--content` : Search for text content within files

**Examples:**
```bash
# Find all PDF files
python main.py search ./Documents --extension .pdf

# Find large files (over 100MB)
python main.py search ./Downloads --size-min 100

# Find files modified in last 7 days
python main.py search ./Projects --modified-days 7

# Find files by name pattern
python main.py search ./Documents --name "report*"

# Search for text content
python main.py search ./Documents --content "budget 2024"

# Combine multiple criteria
python main.py search ./Downloads --extension .pdf --size-min 5 --size-max 50
```

**What it does:**
- Recursively searches through all subdirectories
- Displays matching files with size and modification date
- Supports complex queries with multiple filters

---

### 7️⃣ RENAME - Bulk Rename Files

**Syntax:**
```bash
python main.py rename <directory> [--prefix TEXT] [--suffix TEXT] 
                      [--pattern REGEX] [--replacement TEXT]
                      [--sequential] [--by-date] [--date-format FORMAT]
                      [--dry-run]
```

**Options:**
- `--prefix` : Add prefix to all filenames
- `--suffix` : Add suffix to all filenames (before extension)
- `--pattern` : Regex pattern to match in filenames
- `--replacement` : Replacement text for pattern match
- `--sequential` : Add sequential numbers (001, 002, 003...)
- `--by-date` : Rename files by modification date
- `--date-format` : Date format (default: `%Y-%m-%d`)
- `--dry-run` : Preview changes without renaming

**Examples:**
```bash
# Add prefix to all files
python main.py rename ./Photos --prefix "vacation_"

# Add suffix to filenames
python main.py rename ./Documents --suffix "_backup"

# Add sequential numbers
python main.py rename ./Images --sequential

# Find and replace in filenames
python main.py rename ./Files --pattern "old_name" --replacement "new_name"

# Rename by modification date
python main.py rename ./Photos --by-date

# Custom date format (YYYYMMDD)
python main.py rename ./Photos --by-date --date-format "%Y%m%d"

# Preview renaming
python main.py rename ./Files --prefix "new_" --dry-run
```

**What it does:**
- Renames files only in the specified directory (not recursive)
- Handles duplicate names automatically
- Preserves file extensions
- Shows before/after for each file

---

### 8️⃣ STATS - Analyze Folder Statistics

**Syntax:**
```bash
python main.py stats <directory>
```

**Examples:**
```bash
# Analyze folder contents
python main.py stats ./Downloads

# Analyze specific subfolder
python main.py stats ./Projects/2024
```

**What it does:**
- Scans all files recursively
- Shows total files and size
- File type distribution (top 10 extensions)
- Size category breakdown
- Lists 10 largest files with paths
- Percentage-based statistics

---

## 🎨 Design Decisions

### 1. **Modular Architecture**
- **Why**: Each feature is a separate module for maintainability
- **Structure**: `organizer/` contains specialized modules (duplicate_finder, cleanup, search, etc.)
- **Benefit**: Easy to add new features without affecting existing code

### 2. **Mode-Based Organization**
- **Why**: Different users have different organization preferences
- **Implementation**: Base class `OrganizerMode` with specific implementations (ExtensionOrganizer, DateOrganizer, SizeOrganizer)
- **Benefit**: Extensible system - new modes can be added easily

### 3. **JSON Configuration**
- **Why**: Users need customizable file categorization
- **Files**: `config/rules.json` for file type rules, `config/settings.json` for app settings
- **Benefit**: No code changes needed to customize behavior

### 4. **Dry-Run First Philosophy**
- **Why**: File operations are risky - users need to preview changes
- **Implementation**: All destructive operations support `--dry-run` flag
- **Benefit**: Prevents accidental data loss

### 5. **History & Undo System**
- **Why**: Users might want to revert organization
- **Implementation**: `logs/history.json` stores last operation's file movements
- **Benefit**: Easy rollback of changes

### 6. **Recursive Organization Strategy**
- **Why**: Users wanted to organize nested folders individually
- **Implementation**: When recursive flag is set, files in subdirectories are organized within their parent folder, not moved to root
- **Benefit**: Maintains folder structure while organizing content

### 7. **Unpack Feature**
- **Why**: Users wanted flexibility to reorganize with different methods
- **Implementation**: Separate `unpack` command that flattens folder structure
- **Benefit**: Enables workflow: organize → unpack → reorganize differently

### 8. **MD5-Based Duplicate Detection**
- **Why**: Filename comparison isn't reliable for duplicates
- **Implementation**: hashlib.md5() compares file content, not names
- **Benefit**: 100% accurate duplicate detection

### 9. **Standard Library Only**
- **Why**: Minimize dependencies and installation complexity
- **Implementation**: Uses only Python standard library modules
- **Benefit**: Works on any Python installation without pip installs

### 10. **CLI over GUI**
- **Why**: Command-line tools are faster, automatable, and scriptable
- **Implementation**: argparse-based CLI with clear subcommands
- **Benefit**: Can be used in scripts, cron jobs, and automation workflows

---

## 📁 Project Structure

```
smart-file-organizer/
│
├── main.py                      # Entry point
├── README.md                    # This file
├── .gitignore                   # Git ignore rules
│
├── config/
│   ├── rules.json              # File categorization rules (70+ extensions)
│   └── settings.json           # Application settings
│
├── logs/
│   ├── organizer.log          # Operation logs
│   └── history.json           # Undo history
│
└── organizer/
    ├── __init__.py
    ├── cli.py                 # Command-line interface
    ├── organizer.py           # Core organization logic
    ├── utils.py               # Utility functions
    ├── rules.py               # Rule loading
    ├── history.py             # History management
    ├── duplicate_finder.py    # Duplicate detection
    ├── cleanup.py             # Empty folder cleanup
    ├── search.py              # File search
    ├── renamer.py             # Bulk renaming
    ├── unpacker.py            # Unpack/flatten feature
    └── stats.py               # Folder statistics
    │
    └── modes/
        ├── base.py            # Base organizer class
        ├── extension.py       # Organize by extension
        ├── date.py            # Organize by date
        └── size.py            # Organize by size
```

---

## 🎯 Real-World Use Cases

### 📚 Student Downloads Organization
```bash
# Messy downloads folder with PDFs, images, assignments
python main.py duplicates ~/Downloads --delete    # Remove duplicates first
python main.py organize ~/Downloads               # Organize by type
python main.py cleanup ~/Downloads                # Remove empty folders
```

### 📸 Photo Management
```bash
# Organize vacation photos by date
python main.py organize ~/Photos/Vacation --by date

# Rename with date prefix
python main.py rename ~/Photos/Vacation --by-date --date-format "%Y-%m-%d"

# Find duplicate photos
python main.py duplicates ~/Photos
```

### 💼 Professional Workflow
```bash
# Find large project files
python main.py search ~/Projects --size-min 100

# Organize project files
python main.py organize ~/Projects --by extension --recursive

# Find recent work files
python main.py search ~/Documents --modified-days 7
```

### 🧹 System Cleanup
```bash
# Find all video files
python main.py search C:/ --extension .mp4 --size-min 500

# Clean empty folders
python main.py cleanup ~/Downloads

# Find space-wasting duplicates
python main.py duplicates C:/Users/YourName/ --delete
```

### 🔄 Re-organization Workflow
```bash
# Already organized by extension, want to reorganize by date
python main.py organize ./Photos --by extension    # Initial organization
python main.py unpack ./Photos                      # Flatten everything
python main.py organize ./Photos --by date          # New organization

# Or organize nested folder differently
python main.py organize ./Photos/Documents --by size
```

---

## ⚠️ Safety Features

1. **Dry-Run Mode**: Always test with `--dry-run` before actual operations
2. **Automatic Backups**: History tracking for undo capability
3. **Duplicate Name Handling**: Automatic suffix addition for conflicts
4. **Error Handling**: Graceful handling of permission errors and locked files
5. **Logging**: All operations logged to `logs/organizer.log`
6. **Non-Destructive**: Original files never modified, only moved/renamed

---

## 🔧 Configuration

### File Categorization (`config/rules.json`)
Customize how files are categorized by extension:

```json
{
  "Images": [".jpg", ".jpeg", ".png", ".gif", ".bmp", ".svg"],
  "Documents": [".pdf", ".docx", ".txt", ".xlsx", ".pptx"],
  "Videos": [".mp4", ".mkv", ".avi", ".mov"],
  "Code": [".py", ".java", ".cpp", ".js", ".html"]
}
```

**Supported Categories (70+ extensions):**
- Images (9 formats)
- Documents (7 formats)
- Spreadsheets (4 formats)
- Presentations (4 formats)
- Videos (7 formats)
- Music (7 formats)
- Archives (7 formats)
- Code (13 languages)
- Executables (6 types)
- Ebooks (4 formats)
- Databases (4 formats)
- Fonts (4 formats)
- 3D Models (5 formats)

### Application Settings (`config/settings.json`)
```json
{
  "exclude_folders": [".git", "node_modules", "__pycache__"]
}
```

---

## 💡 Pro Tips

1. **Always dry-run first**: Use `--dry-run` to preview changes
2. **Combine with system tools**: Pipe output to text files for records
3. **Use recursive wisely**: Recursive mode organizes each subdirectory independently
4. **Search before organize**: Use `stats` command to understand folder contents
5. **Unpack for flexibility**: Reorganize easily by unpacking first
6. **Automate workflows**: Create bash/PowerShell scripts for repeated tasks
7. **Regular cleanup**: Schedule periodic duplicate scans and empty folder cleanup

---

## 🤝 Contributing

Contributions are welcome! Feel free to:
- Submit bug reports
- Suggest new features
- Create pull requests
- Improve documentation

---

## 📄 License

MIT License - Free to use and modify

---

## 👨‍💻 Author

Created as a solution to everyday file management challenges. Designed with real-world use cases in mind.

---

## 📞 Support

For issues, questions, or suggestions:
- Open an issue on GitHub
- Check existing documentation
- Review examples in this README

---

**Happy Organizing! 🎉**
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
