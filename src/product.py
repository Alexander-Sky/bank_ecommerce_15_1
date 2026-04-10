from src.base_product import BaseProduct
from src.mixin_log import MixinLog


class Product(MixinLog, BaseProduct):  # ← Миксин ПЕРВЫЙ!
    """Класс для представления товара."""

    name: str
    description: str
    __price: float
    quantity: int

    def __init__(self, name: str, description: str, price: float, quantity: int, *args, **kwargs) -> None:
        self.name = name
        self.description = description
        self.__price = price
        self.quantity = quantity
        # Передаём все аргументы в миксин
        super().__init__(name, description, price, quantity, *args, **kwargs)

    @property
    def price(self) -> float:
        return self.__price

    @price.setter
    def price(self, new_price: float) -> None:
        if new_price <= 0:
            print("Цена не должна быть нулевая или отрицательная")
            return
        if new_price < self.__price:
            answer = input(f"Цена понижается с {self.__price} до {new_price}. Подтвердите (y/n): ")
            if answer.lower() != "y":
                print("Изменение цены отменено")
                return
        self.__price = new_price

    @classmethod
    def new_product(cls, product_data: dict, existing_products: list = None) -> "Product":
        if existing_products is not None:
            for existing in existing_products:
                if existing.name.lower() == product_data["name"].lower():
                    existing.quantity += product_data["quantity"]
                    if product_data["price"] > existing.price:
                        existing.price = product_data["price"]
                    return existing
        return cls(
            name=product_data["name"],
            description=product_data["description"],
            price=product_data["price"],
            quantity=product_data["quantity"],
        )

    def __str__(self) -> str:
        return f"{self.name}, {self.price} руб. Остаток: {self.quantity} шт."

    def __add__(self, other: "Product") -> float:
        if type(self) is not type(other):
            raise TypeError("Нельзя складывать товары разных классов")
        return self.price * self.quantity + other.price * other.quantity
