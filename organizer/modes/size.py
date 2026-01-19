from organizer.modes.base import OrganizerMode

class SizeOrganizer(OrganizerMode):
    """
    Organize files by their size:
    - Small: < 1MB
    - Medium: 1MB - 50MB
    - Large: 50MB - 500MB
    - Huge: > 500MB
    """

    def get_target_folder(self, file_path):
        size_bytes = file_path.stat().st_size
        size_mb = size_bytes / (1024 * 1024)

        if size_mb < 1:
            return "Small (< 1MB)"
        elif size_mb < 50:
            return "Medium (1-50MB)"
        elif size_mb < 500:
            return "Large (50-500MB)"
        else:
            return "Huge (> 500MB)"
