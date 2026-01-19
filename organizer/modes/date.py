from organizer.modes.base import OrganizerMode
from datetime import datetime

class DateOrganizer(OrganizerMode):

    def get_target_folder(self, file_path):
        timestamp = file_path.stat().st_mtime
        date = datetime.fromtimestamp(timestamp)
        return f"{date.year}/{date.strftime('%B')}"
