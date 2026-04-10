import pytest
from src.product import Product
from src.smartphone import Smartphone
from src.lawn_grass import LawnGrass


def test_mixin_log_product(capsys):
    """Тест, что миксин выводит информацию при создании Product."""
    Product("Тест", "Описание", 1000, 5)  # ← убрали переменную p
    captured = capsys.readouterr()
    assert "Product('Тест', 'Описание', 1000, 5)" in captured.out


def test_mixin_log_smartphone(capsys):
    """Тест, что миксин выводит информацию при создании Smartphone."""
    Smartphone("iPhone", "Хороший", 100000, 10, 98.5, "15", 256, "Black")  # ← убрали s
    captured = capsys.readouterr()
    assert "Smartphone('iPhone', 'Хороший', 100000, 10, 98.5, '15', 256, 'Black')" in captured.out


def test_mixin_log_lawn_grass(capsys):
    """Тест, что миксин выводит информацию при создании LawnGrass."""
    LawnGrass("Трава", "Зелёная", 500, 20, "Россия", "7 дней", "Зелёный")  # ← убрали g
    captured = capsys.readouterr()
    assert "LawnGrass('Трава', 'Зелёная', 500, 20, 'Россия', '7 дней', 'Зелёный')" in captured.out
