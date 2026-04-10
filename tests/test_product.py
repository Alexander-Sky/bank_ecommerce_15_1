import pytest
from src.base_model import BaseModel
from src.base_product import BaseProduct
from src.product import Product
from src.smartphone import Smartphone


def test_product_initialization():
    p = Product("Ноутбук", "Мощный", 150000, 10)
    assert p.name == "Ноутбук"


def test_price_getter():
    p = Product("Телефон", "Смартфон", 50000, 5)
    assert p.price == 50000


def test_price_setter_positive():
    p = Product("Телефон", "Смартфон", 50000, 5)
    p.price = 60000
    assert p.price == 60000


def test_price_setter_zero_or_negative(capsys):
    p = Product("Телефон", "Смартфон", 50000, 5)
    p.price = 0
    captured = capsys.readouterr()
    assert "Цена не должна быть нулевая или отрицательная" in captured.out
    assert p.price == 50000


def test_new_product_no_duplicate():
    p = Product.new_product({"name": "Планшет", "description": "10 дюймов", "price": 25000, "quantity": 3})
    assert p.name == "Планшет"


def test_new_product_with_duplicate():
    existing = Product("Ноутбук", "Игровой", 80000, 2)
    result = Product.new_product(
        {"name": "Ноутбук", "description": "Игровой", "price": 90000, "quantity": 3}, existing_products=[existing]
    )
    assert result is existing
    assert existing.quantity == 5
    assert existing.price == 90000


def test_product_str():
    p = Product("Телефон", "Смартфон", 50000, 10)
    assert str(p) == "Телефон, 50000 руб. Остаток: 10 шт."


def test_product_add_same_class():
    p1 = Product("A", "", 100, 10)
    p2 = Product("B", "", 200, 2)
    assert (p1 + p2) == 100 * 10 + 200 * 2


def test_product_add_different_classes():
    p = Product("Обычный", "", 100, 1)
    s = Smartphone("iPhone", "", 200, 1, 95.5, "15", 256, "Gray")
    with pytest.raises(TypeError, match="Нельзя складывать товары разных классов"):
        _ = p + s


def test_base_product_is_abstract():
    """Проверяем, что BaseProduct — абстрактный класс."""
    assert BaseProduct.__abstractmethods__ is not None


def test_product_inherits_from_base():
    """Проверяем, что Product наследует BaseProduct."""
    assert issubclass(Product, BaseProduct)


def test_product_inherits_from_base_model():
    """Проверяем, что Product наследует BaseModel."""
    assert issubclass(Product, BaseModel)