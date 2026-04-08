from src.product import Product


def test_product_initialization():
    product = Product("Ноутбук", "Мощный игровой", 150000.0, 10)
    assert product.name == "Ноутбук"
    assert product.description == "Мощный игровой"
    assert product.price == 150000.0
    assert product.quantity == 10


def test_product_price_getter():
    product = Product("Телефон", "Смартфон", 50000.0, 5)
    assert product.price == 50000.0


def test_product_price_setter_positive():
    product = Product("Телефон", "Смартфон", 50000.0, 5)
    product.price = 60000.0
    assert product.price == 60000.0


def test_product_price_setter_zero_or_negative(capsys):
    product = Product("Телефон", "Смартфон", 50000.0, 5)
    product.price = 0
    captured = capsys.readouterr()
    assert "Цена не должна быть нулевая или отрицательная" in captured.out
    assert product.price == 50000.0

    product.price = -100
    captured = capsys.readouterr()
    assert "Цена не должна быть нулевая или отрицательная" in captured.out
    assert product.price == 50000.0


def test_new_product_no_duplicate():
    product = Product.new_product({
        "name": "Планшет",
        "description": "10 дюймов",
        "price": 25000.0,
        "quantity": 3
    })
    assert product.name == "Планшет"
    assert product.price == 25000.0
    assert product.quantity == 3


def test_new_product_with_duplicate():
    existing = Product("Ноутбук", "Игровой", 80000.0, 2)
    result = Product.new_product(
        {"name": "Ноутбук", "description": "Игровой", "price": 90000.0, "quantity": 3},
        existing_products=[existing]
    )
    assert result is existing
    assert existing.quantity == 5
    assert existing.price == 90000.0


def test_product_str():
    product = Product("Телефон", "Смартфон", 50000.0, 10)
    assert str(product) == "Телефон, 50000.0 руб. Остаток: 10 шт."


def test_product_add():
    p1 = Product("A", "Описание", 100, 10)
    p2 = Product("B", "Описание", 200, 2)
    assert (p1 + p2) == 100 * 10 + 200 * 2  # 1400


def test_product_add_type_error():
    p1 = Product("A", "Описание", 100, 10)
    try:
        p1 + 42
    except TypeError as e:
        assert str(e) == "Можно складывать только объекты Product"
    else:
        assert False, "Expected TypeError"