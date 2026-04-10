from src.lawn_grass import LawnGrass


def test_lawn_grass_initialization():
    g = LawnGrass("Трава", "Зелёная", 500, 20, "Россия", "7 дней", "Зелёный")
    assert g.name == "Трава"
    assert g.country == "Россия"
    assert g.germination_period == "7 дней"
    assert g.color == "Зелёный"
    assert g.price == 500
    assert g.quantity == 20


def test_lawn_grass_str():
    g = LawnGrass("Трава", "", 500, 20, "Россия", "7 дней", "Зелёный")
    assert "Трава" in str(g)
    assert "500" in str(g)
