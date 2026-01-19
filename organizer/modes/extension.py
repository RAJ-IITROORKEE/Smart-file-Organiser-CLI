from organizer.modes.base import OrganizerMode
from organizer.rules import get_category

class ExtensionOrganizer(OrganizerMode):

    def get_target_folder(self, file_path):
        filename = file_path.name
        return get_category(filename)
