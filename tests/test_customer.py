import pytest
from customer import Customer
from coffee import Coffee
from order import Order

def setup_function():
    Order.all = []
    Customer.all = []

def test_customer_name_validation():
    with pytest.raises(Exception):
        Customer("")  # too short
    with pytest.raises(Exception):
        Customer("ThisNameIsWayTooLongForTheLimit")
    with pytest.raises(Exception):
        Customer(123)

    c = Customer("James")
    assert c.name == "James"

def test_customer_orders_and_coffees():
    c = Customer("Alice")
    latte = Coffee("Latte")
    espresso = Coffee("Espresso")

    o1 = c.create_order(latte, 3.5)
    o2 = c.create_order(espresso, 4.0)

    assert o1 in c.orders()
    assert o2 in c.orders()
    assert set(coffee.name for coffee in c.coffees()) == {"Latte", "Espresso"}

def test_most_aficionado():
    c1 = Customer("James")
    c2 = Customer("Alice")
    latte = Coffee("Latte")

    c1.create_order(latte, 5.0)
    c1.create_order(latte, 4.0)
    c2.create_order(latte, 3.0)

    assert Customer.most_aficionado(latte) == c1
