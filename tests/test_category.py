import pytest

from src.base_model import BaseModel
from src.category import Category
from src.product import Product


def test_category_initialization():
    product1 = Product("Телефон", "Смартфон", 50000.0, 5)
    product2 = Product("Чехол", "Силиконовый", 1000.0, 20)
    category = Category("Электроника", "Разные гаджеты", [product1, product2])
    assert category.name == "Электроника"
    assert category.description == "Разные гаджеты"
    assert "Телефон" in category.products
    assert "Чехол" in category.products


def test_category_counters():
    Category.category_count = 0
    Category.product_count = 0

    product1 = Product("Ноутбук", "Мощный", 80000.0, 3)
    product2 = Product("Мышь", "Беспроводная", 2000.0, 15)
    category1 = Category("Компьютеры", "Техника", [product1, product2])

    product3 = Product("Футболка", "Хлопок", 1500.0, 10)
    category2 = Category("Одежда", "Мужская", [product3])

    assert Category.category_count == 2
    assert Category.product_count == 3

    assert category1.name == "Компьютеры"
    assert category2.name == "Одежда"


def test_add_product():
    Category.category_count = 0
    Category.product_count = 0

    product1 = Product("Ноутбук", "Мощный", 80000.0, 3)
    category = Category("Компьютеры", "Техника", [])

    assert Category.product_count == 0

    category.add_product(product1)

    assert "Ноутбук" in category.products
    assert Category.product_count == 1


def test_products_property_format():
    product1 = Product("Смартфон", "Новый", 50000.0, 10)
    category = Category("Гаджеты", "Разное", [product1])

    expected = "Смартфон, 50000.0 руб. Остаток: 10 шт."
    assert category.products == expected


def test_category_str():
    p1 = Product("Ноутбук", "Игровой", 80000, 3)
    p2 = Product("Мышь", "Беспроводная", 2000, 15)
    category = Category("Компьютеры", "Техника", [p1, p2])
    # Общее количество: 3 + 15 = 18
    assert str(category) == "Компьютеры, количество продуктов: 18 шт."


def test_category_iterator():
    p1 = Product("Ноутбук", "Игровой", 80000, 3)
    p2 = Product("Мышь", "Беспроводная", 2000, 15)
    category = Category("Компьютеры", "Техника", [p1, p2])

    products_from_iter = []
    for product in category:
        products_from_iter.append(product)

    assert len(products_from_iter) == 2
    assert products_from_iter[0].name == "Ноутбук"
    assert products_from_iter[1].name == "Мышь"


def test_add_product_invalid_type():
    category = Category("Тест", "Описание", [])
    with pytest.raises(TypeError, match="Можно добавлять только объекты Product или его наследников"):
        category.add_product("не продукт")


def test_category_inherits_from_base_model():
    """Проверяем, что Category наследует BaseModel."""
    assert issubclass(Category, BaseModel)
