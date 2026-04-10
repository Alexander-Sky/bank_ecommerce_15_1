from abc import ABC, abstractmethod


class BaseModel(ABC):
    """Абстрактный базовый класс для сущностей с именем и описанием."""

    def __init__(self) -> None:
        """Конструктор без аргументов (только для цепочки наследования)."""
        super().__init__()

    @property
    @abstractmethod
    def name(self) -> str:
        """Название сущности."""
        pass

    @property
    @abstractmethod
    def description(self) -> str:
        """Описание сущности."""
        pass

    @abstractmethod
    def __str__(self) -> str:
        """Строковое представление."""
        pass
