from src.product import Product


class Category:
    """Класс для представления категории товаров."""

    category_count: int = 0
    product_count: int = 0

    name: str
    description: str
    __products: list[Product]

    def __init__(self, name: str, description: str, products: list[Product]) -> None:
        """
        Инициализация категории
        """
        self.name = name
        self.description = description
        self.__products = products

        Category.category_count += 1
        Category.product_count += len(self.__products)

    def add_product(self, product: Product) -> None:
        """
        Метод для добавления продукта в категорию.
        """
        self.__products.append(product)
        Category.product_count += 1

    @property
    def products(self) -> str:
        """
        Геттер для вывода списка товаров в виде строки.
        Теперь использует __str__ продукта.
        """
        result = ""
        for product in self.__products:
            result += str(product) + "\n"
        return result.rstrip("\n")

    def __str__(self) -> str:
        """
        Строковое представление категории.
        """
        total_quantity = sum(product.quantity for product in self.__products)
        return f"{self.name}, количество продуктов: {total_quantity} шт."

    # Доп. задание: итератор
    def __iter__(self):
        return CategoryIterator(self)


class CategoryIterator:
    """Итератор для перебора товаров в категории."""

    def __init__(self, category: Category):
        self._products = category._Category__products
        self._index = 0

    def __iter__(self):
        return self

    def __next__(self):
        if self._index < len(self._products):
            product = self._products[self._index]
            self._index += 1
            return product
        raise StopIteration
