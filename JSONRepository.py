# data access layer
import json
import os
from typing import List, TypeVar, Generic

T = TypeVar('T')

class JsonRepository(Generic[T]): # операції зі збереження
    def __init__(self, filename: str):
        self._filename = filename

    def save_all(self, data: List[T]):
            try:
                data_to_save = [item.to_dict() for item in data]
                with open(self._filename, 'w', encoding='utf-8') as f:
                    json.dump(data_to_save, f, ensure_ascii=False, indent=4)
                
            except AttributeError:
                raise Exception("Об'єкти не мають методу to_dict()!")
            except IOError as e:
                raise Exception(f"Помилка запису у файл {self._filename}: {e}")

    def load_all(self) -> List[dict]:
        if not os.path.exists(self._filename):
            return []
        try:
            with open(self._filename, 'r', encoding='utf-8') as f:
                return json.load(f)
        except (IOError, json.JSONDecodeError):
            return []