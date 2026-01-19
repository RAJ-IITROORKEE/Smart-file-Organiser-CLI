from abc import ABC, abstractmethod

class OrganizerMode(ABC):
    """
    Base class for all organizing strategies.
    """

    @abstractmethod
    def get_target_folder(self, file_path):
        pass
