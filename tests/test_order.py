import pytest
from order import Order
from customer import Customer
from coffee import Coffee

def setup_function():
    Order.all = []
    Customer.all = []

def test_order_validations():
    c = Customer("James")
    latte = Coffee("Latte")

    # valid order
    o = Order(c, latte, 5.0)
    assert o.customer == c
    assert o.coffee == latte
    assert o.price == 5.0

    # invalid price type
    with pytest.raises(Exception):
        Order(c, latte, "5")

    # invalid price range
    with pytest.raises(Exception):
        Order(c, latte, 0.5)
    with pytest.raises(Exception):
        Order(c, latte, 15.0)

    # invalid customer type
    with pytest.raises(Exception):
        Order("NotCustomer", latte, 3.0)

    # invalid coffee type
    with pytest.raises(Exception):
        Order(c, "NotCoffee", 3.0)
