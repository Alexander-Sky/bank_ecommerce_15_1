import pytest

from src.order import Order
from src.product import Product


def test_order_initialization():
    """Тест корректной инициализации заказа."""
    product = Product("Ноутбук", "Мощный", 50000, 10)
    order = Order(product, 3)

    assert order.product is product
    assert order.quantity == 3
    assert order.total_cost == 150000
    assert "Заказ: Ноутбук" in order.name
    assert "Заказ товара Ноутбук в количестве 3 шт." in order.description


def test_order_reduces_quantity():
    """Тест, что заказ уменьшает количество товара на складе."""
    product = Product("Мышь", "Беспроводная", 1000, 5)
    assert product.quantity == 5

    order = Order(product, 2)
    assert order.quantity == 2  # ← добавили проверку
    assert product.quantity == 3


def test_order_invalid_quantity():
    """Тест на недопустимое количество."""
    product = Product("Телефон", "Смартфон", 50000, 5)

    with pytest.raises(ValueError, match="Количество товара должно быть положительным"):
        Order(product, 0)

    with pytest.raises(ValueError, match="Количество товара должно быть положительным"):
        Order(product, -5)


def test_order_insufficient_stock():
    """Тест при недостатке товара на складе."""
    product = Product("Планшет", "10 дюймов", 25000, 2)

    with pytest.raises(ValueError, match="Недостаточно товара на складе. Доступно: 2"):
        Order(product, 5)


def test_order_invalid_product():
    """Тест на передачу не продукта."""
    with pytest.raises(TypeError, match="Можно заказать только объекты Product или его наследников"):
        Order("не продукт", 1)  # type: ignore


def test_order_str():
    """Тест строкового представления заказа."""
    product = Product("Книга", "Интересная", 500, 10)
    order = Order(product, 4)
    assert str(order) == "Заказ: Книга, 4 шт. на сумму 2000 руб."
