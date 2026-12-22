from addition import add
from buyLotsOfFruit import buyLotsOfFruit
from shop import FruitShop
from shopSmart import shopSmart


def test_addition():
    assert add(1, 1) == 2
    assert add(2, 3) == 5
    assert add(10, -2.1) == 7.9


def test_buy_lots_of_fruit():
    order = [("apples", 2.0), ("pears", 3.0), ("limes", 4.0)]
    assert buyLotsOfFruit(order) == 12.25
    assert buyLotsOfFruit([("unknown", 1.0)]) is None


def test_shop_smart():
    shop1 = FruitShop("shop1", {"apples": 2.0, "oranges": 1.0})
    shop2 = FruitShop("shop2", {"apples": 1.0, "oranges": 5.0})
    shops = [shop1, shop2]
    assert shopSmart([("apples", 1.0), ("oranges", 3.0)], shops).getName() == "shop1"
    assert shopSmart([("apples", 3.0)], shops).getName() == "shop2"
