import argparse
from organizer.organizer import organize_files, undo_last_operation


def run():
    parser = argparse.ArgumentParser(
        description="Smart File Organizer CLI"
    )

    parser.add_argument(
        "path",
        nargs="?",
        help="Path of directory to organize"
    )

    parser.add_argument(
        "--by",
        choices=["extension", "date"],
        default="extension",
        help="Organization mode (default: extension)"
    )

    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Preview changes without moving files"
    )

    parser.add_argument(
        "--undo",
        action="store_true",
        help="Undo the last organize operation"
    )

    args = parser.parse_args()

    if args.undo:
        undo_last_operation()
        return

    if not args.path:
        parser.print_help()
        return

    organize_files(
        directory=args.path,
        mode=args.by,
        dry_run=args.dry_run
    )
