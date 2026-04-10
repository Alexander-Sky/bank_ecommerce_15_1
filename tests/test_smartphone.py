from src.smartphone import Smartphone


def test_smartphone_initialization():
    s = Smartphone("iPhone", "Хороший", 100000, 10, 98.5, "15 Pro", 256, "Black")
    assert s.name == "iPhone"
    assert s.efficiency == 98.5
    assert s.model == "15 Pro"
    assert s.memory == 256
    assert s.color == "Black"
    assert s.price == 100000
    assert s.quantity == 10


def test_smartphone_str():
    s = Smartphone("iPhone", "", 100000, 10, 98.5, "15 Pro", 256, "Black")
    assert "iPhone" in str(s)
    assert "100000" in str(s)
