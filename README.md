# E-commerce проект для банковских операций

## Описание
Проект реализует иерархию классов интернет-магазина с использованием наследования, инкапсуляции,
геттеров/сеттеров, магических методов, абстрактных классов, миксинов и множественного наследования.

---

## Реализовано

### Версия 14.1
- Класс `Product` с атрибутами: `name`, `description`, `price`, `quantity`
- Класс `Category` с атрибутами: `name`, `description`, `products`
- Автоматический подсчёт количества категорий и товаров (атрибуты класса)
- Тесты с покрытием 100%

### Версия 14.2
- Приватный атрибут `__products` в классе `Category` (инкапсуляция)
- Метод `add_product()` для добавления товара в категорию
- Геттер `@property` для атрибута `products`
- Приватный атрибут `__price` в классе `Product` с геттером и сеттером
- Класс-метод `new_product()` с проверкой дубликатов

### Версия 15.1
- Магические методы `__str__` для `Product` и `Category`
- Магический метод `__add__` для `Product`
- Итератор `CategoryIterator` для перебора товаров категории

### Версия 16.1
- Наследование: классы `Smartphone` и `LawnGrass` от `Product`
- Ограничение сложения: только одинаковые классы (`type()`)
- Ограничение `add_product()`: проверка через `isinstance()`

### Версия 16.2 (текущая)
- **Абстрактный класс `BaseProduct`** — общий интерфейс для всех продуктов
- **Абстрактный класс `BaseModel`** — общий интерфейс для сущностей с именем и описанием
- **Класс-миксин `MixinLog`** — логирует создание объектов с **полным набором аргументов**
- **Класс `Order`** — заказ на один товар с проверкой остатков
- **Правильный MRO** — миксин первым в цепочке наследования `Product`
- Тесты покрывают всю функциональность, общее покрытие — **93%**

---

## Структура проекта

bank_ecommerce_15_1/
├── src/
│ ├── init.py
│ ├── base_model.py # абстрактный BaseModel
│ ├── base_product.py # абстрактный BaseProduct
│ ├── mixin_log.py # миксин для логирования
│ ├── product.py # Product (MixinLog, BaseProduct)
│ ├── smartphone.py # Smartphone (наследник Product)
│ ├── lawn_grass.py # LawnGrass (наследник Product)
│ ├── category.py # Category (наследник BaseModel)
│ └── order.py # Order (наследник BaseModel)
├── tests/
│ ├── test_category.py
│ ├── test_product.py
│ ├── test_smartphone.py
│ ├── test_lawn_grass.py
│ ├── test_mixin_log.py
│ └── test_order.py
└── README.md

## Установка и запуск

```bash
# Клонируем репозиторий
git clone https://github.com/Alexander-Sky/bank_ecommerce_15_1.git
cd bank_ecommerce_15_1

# Устанавливаем зависимости через poetry
poetry install

# Активируем окружение
poetry shell


### Запуск тестов и проверка качества кода

bash

# Линтеры и форматтеры
isort .
black .
flake8

# Тесты с покрытием
pytest --cov=src --cov-report=term
pytest --cov=src --cov-report=html  # для детального отчёта в браузере


### Пример использования

python

from src.product import Product
from src.smartphone import Smartphone
from src.lawn_grass import LawnGrass
from src.category import Category
from src.order import Order

# Создание продуктов (миксин автоматически выводит лог)
product1 = Product("Ноутбук", "Мощный", 50000, 10)
smartphone = Smartphone("iPhone 15", "512GB", 210000, 8, 98.2, "15", 512, "Gray")
grass = LawnGrass("Трава", "Зелёная", 500, 20, "Россия", "7 дней", "Зелёный")

# Создание заказа
order = Order(product1, 3)
print(order)                    # Заказ: Ноутбук, 3 шт. на сумму 150000 руб.
print(order.total_cost)         # 150000

# Количество товара уменьшилось
print(product1.quantity)        # 7

# Категория с общим интерфейсом BaseModel
category = Category("Электроника", "Гаджеты", [smartphone, grass])
print(category.name)            # Электроника
print(category)                 # Электроника, количество продуктов: 28 шт.
    

### Результаты тестов

Name                  Stmts   Miss  Cover   Missing
---------------------------------------------------
src\__init__.py           0      0   100%
src\base_model.py        15      3    80%   15, 21, 26
src\base_product.py      14      3    79%   14, 20, 25
src\category.py          46      1    98%   56
src\lawn_grass.py         7      0   100%
src\mixin_log.py          4      0   100%
src\order.py             32      0   100%
src\product.py           39      4    90%   31-34
src\smartphone.py         8      0   100%
---------------------------------------------------
TOTAL                   165     11    93%


### Требования к окружению

Python 3.14+

Poetry


### Автор

Alexander-Sky