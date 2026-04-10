from abc import ABC, abstractmethod


class BaseProduct(ABC):
    """Абстрактный базовый класс для всех продуктов."""


    def __init__(self) -> None:
        """Конструктор без аргументов (только для цепочки наследования)."""
        super().__init__()

    @abstractmethod
    def __str__(self) -> str:
        """Строковое представление продукта."""
        pass

    @property
    @abstractmethod
    def price(self) -> float:
        """Геттер цены."""
        pass

    @abstractmethod
    def __add__(self, other: "BaseProduct") -> float:
        """Сложение продуктов."""
        pass
