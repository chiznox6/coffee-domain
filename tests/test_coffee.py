import pytest
from coffee import Coffee
from customer import Customer
from order import Order

def setup_function():
    # reset global state before each test
    Order.all = []
    Customer.all = []

def test_coffee_name_validation():
    with pytest.raises(Exception):
        Coffee("a")  # too short
    with pytest.raises(Exception):
        Coffee(123)  # not a string
    
    coffee = Coffee("Latte")
    assert coffee.name == "Latte"

def test_coffee_name_cannot_change():
    coffee = Coffee("Espresso")
    with pytest.raises(Exception):
        coffee.name = "Mocha"  # should not allow change

def test_orders_and_customers_methods():
    c1 = Customer("James")
    c2 = Customer("Alice")
    latte = Coffee("Latte")

    Order(c1, latte, 3.5)
    Order(c2, latte, 4.5)

    assert latte.num_orders() == 2
    assert set(c.name for c in latte.customers()) == {"James", "Alice"}
    assert latte.average_price() == pytest.approx(4.0, rel=1e-2)
