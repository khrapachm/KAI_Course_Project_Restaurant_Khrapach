from abc import ABC, abstractmethod

class BaseService(ABC):
    def __init__(self, repository):
        self._repo = repository
        self._items = []
        self._load_data()

    def save_changes(self):
        self._repo.save_all(self._items)

    @abstractmethod
    def _load_data(self):
        pass

    def get_all(self):
        return self._items