import argparse
from organizer.organizer import organize_files, undo_last_operation
from organizer.duplicate_finder import find_duplicates
from organizer.cleanup import cleanup_empty_folders
from organizer.search import search_files
from organizer.renamer import bulk_rename, rename_by_date
from organizer.unpacker import unpack_files
from organizer.stats import analyze_folder


def run():
    parser = argparse.ArgumentParser(
        description="🚀 Smart File Organizer CLI - Your Ultimate File Management Tool",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  Organize files by extension:
    python main.py organize ./Downloads --by extension
  
  Organize nested folders recursively:
    python main.py organize ./Projects --recursive
  
  Unpack organized files back to root:
    python main.py unpack ./Downloads
  
  Find duplicate files:
    python main.py duplicates ./Documents
  
  Search for large PDF files:
    python main.py search ./Documents --extension .pdf --size-min 10
  
  Bulk rename with prefix:
    python main.py rename ./Photos --prefix "vacation_"
  
  Analyze folder statistics:
    python main.py stats ./Downloads
        """
    )

    subparsers = parser.add_subparsers(dest="command", help="Available commands")

    # ====== ORGANIZE COMMAND ======
    organize_parser = subparsers.add_parser(
        "organize",
        help="Organize files in a directory"
    )
    organize_parser.add_argument(
        "path",
        help="Path of directory to organize"
    )
    organize_parser.add_argument(
        "--by",
        choices=["extension", "date", "size"],
        default="extension",
        help="Organization mode (default: extension)"
    )
    organize_parser.add_argument(
        "--recursive",
        action="store_true",
        help="Organize files in subdirectories as well"
    )
    organize_parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Preview changes without moving files"
    )

    # ====== UNDO COMMAND ======
    subparsers.add_parser(
        "undo",
        help="Undo the last organize operation"
    )

    # ====== UNPACK COMMAND ======
    unpack_parser = subparsers.add_parser(
        "unpack",
        help="Move all files from subdirectories back to root folder"
    )
    unpack_parser.add_argument(
        "path",
        help="Path to unpack"
    )
    unpack_parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Preview changes without moving files"
    )

    # ====== DUPLICATES COMMAND ======
    duplicates_parser = subparsers.add_parser(
        "duplicates",
        help="Find and manage duplicate files"
    )
    duplicates_parser.add_argument(
        "path",
        help="Path to search for duplicates"
    )
    duplicates_parser.add_argument(
        "--delete",
        action="store_true",
        help="Delete duplicate files (keeps one copy)"
    )

    # ====== CLEANUP COMMAND ======
    cleanup_parser = subparsers.add_parser(
        "cleanup",
        help="Remove empty folders"
    )
    cleanup_parser.add_argument(
        "path",
        help="Path to clean"
    )
    cleanup_parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Preview what would be deleted"
    )

    # ====== SEARCH COMMAND ======
    search_parser = subparsers.add_parser(
        "search",
        help="Search for files matching criteria"
    )
    search_parser.add_argument(
        "path",
        help="Path to search in"
    )
    search_parser.add_argument(
        "--name",
        help="Filename pattern (e.g., *.txt, report*)"
    )
    search_parser.add_argument(
        "--extension",
        help="File extension (e.g., .pdf, .jpg)"
    )
    search_parser.add_argument(
        "--size-min",
        type=float,
        help="Minimum file size in MB"
    )
    search_parser.add_argument(
        "--size-max",
        type=float,
        help="Maximum file size in MB"
    )
    search_parser.add_argument(
        "--modified-days",
        type=int,
        help="Find files modified within last N days"
    )
    search_parser.add_argument(
        "--content",
        help="Search for text content within files"
    )

    # ====== RENAME COMMAND ======
    rename_parser = subparsers.add_parser(
        "rename",
        help="Bulk rename files"
    )
    rename_parser.add_argument(
        "path",
        help="Path containing files to rename"
    )
    rename_parser.add_argument(
        "--pattern",
        help="Regex pattern to match in filenames"
    )
    rename_parser.add_argument(
        "--replacement",
        help="Replacement text for pattern"
    )
    rename_parser.add_argument(
        "--prefix",
        help="Add prefix to filenames"
    )
    rename_parser.add_argument(
        "--suffix",
        help="Add suffix to filenames"
    )
    rename_parser.add_argument(
        "--sequential",
        action="store_true",
        help="Add sequential numbers (001, 002, ...)"
    )
    rename_parser.add_argument(
        "--by-date",
        action="store_true",
        help="Rename files by modification date"
    )
    rename_parser.add_argument(
        "--date-format",
        default="%Y-%m-%d",
        help="Date format (default: %%Y-%%m-%%d)"
    )
    rename_parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Preview changes without renaming"
    )

    # ====== STATS COMMAND ======
    stats_parser = subparsers.add_parser(
        "stats",
        help="Analyze folder and show statistics"
    )
    stats_parser.add_argument(
        "path",
        help="Path to analyze"
    )

    args = parser.parse_args()

    # Handle commands
    if args.command == "organize":
        organize_files(
            directory=args.path,
            mode=args.by,
            dry_run=args.dry_run,
            recursive=args.recursive
        )
    
    elif args.command == "undo":
        undo_last_operation()
    
    elif args.command == "unpack":
        unpack_files(args.path, dry_run=args.dry_run)
    
    elif args.command == "duplicates":
        action = "delete" if args.delete else "list"
        find_duplicates(args.path, action=action)
    
    elif args.command == "cleanup":
        cleanup_empty_folders(args.path, dry_run=args.dry_run)
    
    elif args.command == "search":
        search_files(
            directory=args.path,
            name=args.name,
            extension=args.extension,
            size_min=args.size_min,
            size_max=args.size_max,
            modified_days=args.modified_days,
            content=args.content
        )
    
    elif args.command == "rename":
        if args.by_date:
            rename_by_date(
                directory=args.path,
                date_format=args.date_format,
                dry_run=args.dry_run
            )
        else:
            bulk_rename(
                directory=args.path,
                pattern=args.pattern,
                replacement=args.replacement,
                prefix=args.prefix,
                suffix=args.suffix,
                sequential=args.sequential,
                dry_run=args.dry_run
            )
    
    elif args.command == "stats":
        analyze_folder(args.path)
    
    else:
        parser.print_help()

