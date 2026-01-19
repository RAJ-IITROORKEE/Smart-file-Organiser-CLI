# Smart File Organizer CLI

## 📌 Problem Statement
Over time, folders like **Downloads** or **Desktop** become cluttered with files of different types, making it difficult to find documents and maintain organization. Manually sorting files is repetitive, time-consuming, and error-prone.

The **Smart File Organizer CLI** is a command-line utility that automatically organizes files in a directory into categorized folders in a safe, configurable, and user-friendly way.

---

## 🎯 Features
- Organize files by **file extension**
- Configurable categorization rules using JSON
- **Dry-run mode** to preview changes safely
- Handles duplicate filenames automatically
- Logs all file movements
- Clean and easy-to-use CLI interface
- Cross-platform (Windows, macOS, Linux)

---

## 🗂 Project Structure


---

## ⚙️ How It Works
1. The program scans the given directory.
2. Each file is categorized based on its extension.
3. Category rules are loaded from `config/rules.json`.
4. Files are moved into corresponding folders.
5. If a file with the same name exists, a numeric suffix is added.
6. All actions are logged.

---

## ▶️ How to Run

### Prerequisites
- Python 3.x installed on your system

### Commands

Organize a folder:
```bash
python main.py sample_folder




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
