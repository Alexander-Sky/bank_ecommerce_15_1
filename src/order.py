from src.base_model import BaseModel
from src.product import Product


class Order(BaseModel):
    """Класс для представления заказа."""

    def __init__(self, product: Product, quantity: int) -> None:
        """
        Инициализация заказа.

        Args:
            product: Товар, который купили
            quantity: Количество купленного товара
        """
        if not isinstance(product, Product):
            raise TypeError("Можно заказать только объекты Product или его наследников")
        if quantity <= 0:
            raise ValueError("Количество товара должно быть положительным")
        if quantity > product.quantity:
            raise ValueError(f"Недостаточно товара на складе. Доступно: {product.quantity}")

        self._product = product
        self._quantity = quantity
        self._total_cost = product.price * quantity

        # Уменьшаем количество товара на складе
        product.quantity -= quantity

        super().__init__()  # ← вызываем BaseModel.__init__

    @property
    def name(self) -> str:
        """Название заказа (совпадает с названием товара)."""
        return f"Заказ: {self._product.name}"

    @property
    def description(self) -> str:
        """Описание заказа."""
        return f"Заказ товара {self._product.name} в количестве {self._quantity} шт."

    @property
    def product(self) -> Product:
        """Возвращает товар в заказе."""
        return self._product

    @property
    def quantity(self) -> int:
        """Возвращает количество товара."""
        return self._quantity

    @property
    def total_cost(self) -> float:
        """Возвращает итоговую стоимость заказа."""
        return self._total_cost

    def __str__(self) -> str:
        return f"{self.name}, {self._quantity} шт. на сумму {self._total_cost} руб."
