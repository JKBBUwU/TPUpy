from typing import TypedDict


class Order(TypedDict):
    number: int
    city: str
    paid: bool


def run_experiment():
    items = [1, 2]
    text = "hi"
    number = 10
    print("До:", items, id(items), text, id(text), number, id(number))

    def inner(lst, s, n):
        print("Внутри до:", lst, id(lst), s, id(s), n, id(n))
        lst.append(3)
        s = "hello"
        n = 99
        print("Внутри после:", lst, id(lst), s, id(s), n, id(n))

    inner(items, text, number)
    print("После:", items, id(items), text, id(text), number, id(number))


def delivery_cost(distance, /, rate=10, *, base=0):
    return distance * rate + base


def multiply_sizes(*sizes):
    total = 1
    for size in sizes:
        total *= size
    return total


def delivery_card(city, **fields):
    return {"city": city, **fields}


def move_orders(
    source: list[Order], destination: list[Order], cities: set[str]
) -> list[Order]:
    if not isinstance(cities, set) or any(not isinstance(c, str) for c in cities):
        raise TypeError("cities должен быть множеством строк")

    matched = [o for o in source if o["city"] in cities and o["paid"] is True]
    source[:] = [o for o in source if not (o["city"] in cities and o["paid"] is True)]
    destination.extend(matched)
    return destination


def run_case(
    source: list[Order],
    destination: list[Order],
    cities: set[str],
    exp_source: list[Order],
    exp_dest: list[Order],
):
    res = move_orders(source, destination, cities)
    assert source == exp_source
    assert destination == exp_dest
    assert res is destination


def test_one():
    a: Order = {"number": 1041, "city": "Томск", "paid": False}
    b: Order = {"number": 1042, "city": "Томск", "paid": True}
    c: Order = {"number": 1040, "city": "Северск", "paid": True}
    run_case([a, b], [c], {"Томск"}, [a], [c, b])


def test_many():
    o1: Order = {"number": 1, "city": "Томск", "paid": True}
    o2: Order = {"number": 2, "city": "Северск", "paid": True}
    o3: Order = {"number": 3, "city": "Томск", "paid": True}
    run_case([o1, o2, o3], [], {"Томск"}, [o2], [o1, o3])


def test_none():
    o1: Order = {"number": 1, "city": "Омск", "paid": True}
    o2: Order = {"number": 2, "city": "Томск", "paid": False}
    run_case([o1, o2], [], {"Томск"}, [o1, o2], [])


def test_empty_src():
    o1: Order = {"number": 1, "city": "Северск", "paid": True}
    run_case([], [o1], {"Томск"}, [], [o1])


def test_keep_dest():
    first: Order = {"number": 10, "city": "Москва", "paid": True}
    second: Order = {"number": 20, "city": "Томск", "paid": True}
    run_case([second], [first], {"Томск"}, [], [first, second])


def test_empty_cities():
    o1: Order = {"number": 1, "city": "Томск", "paid": True}
    o2: Order = {"number": 2, "city": "Северск", "paid": True}
    run_case([o1, o2], [], set(), [o1, o2], [])


assert delivery_cost(5) == 50
assert delivery_cost(5, 20) == 100
assert delivery_cost(5, rate=20, base=30) == 130
assert multiply_sizes() == 1
assert multiply_sizes(4) == 4
assert multiply_sizes(2, 3, 4) == 24
assert delivery_card("Томск") == {"city": "Томск"}
assert delivery_card("Томск", paid=True) == {"city": "Томск", "paid": True}
assert delivery_card("Северск", street="Мира", house=5) == {
    "city": "Северск",
    "street": "Мира",
    "house": 5,
}
assert delivery_cost(10, 15) == 150
assert delivery_cost(10, rate=15, base=25) == 175
assert multiply_sizes(3, 5) == 15
assert delivery_card("Омск", courier="Иван") == {"city": "Омск", "courier": "Иван"}

# delivery_cost(distance=5, 20)
# delivery_card(city="Томск", "paid")

run_experiment()
test_one()
test_many()
test_none()
test_empty_src()
test_keep_dest()
test_empty_cities()
