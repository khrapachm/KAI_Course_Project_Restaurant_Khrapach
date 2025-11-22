class Ingredient:
    def __init__(self, name: str):
        self._name = name

    @property
    def name(self):
        return self._name

    @name.setter
    def name(self, value):
        if not value: raise ValueError("Назва не може бути порожньою!")
        self._name = value

    def to_dict(self):
        return {"name": self._name}

    def __str__(self):
        return f"- {self._name}"