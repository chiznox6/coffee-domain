from customer import Customer
from coffee import Coffee
from order import Order

# Create customers
c1 = Customer("James")
c2 = Customer("Alice")

# Create coffees
latte = Coffee("Latte")
espresso = Coffee("Espresso")

# Create orders
o1 = Order(c1, latte, 3.5)
o2 = Order(c1, espresso, 4.0)
o3 = Order(c2, latte, 5.0)

print("James' Coffees:", [c.name for c in c1.coffees()])
print("Latte Orders:", latte.num_orders())
print("Latte Avg Price:", latte.average_price())
print("Most Aficionado (Latte):", Customer.most_aficionado(latte).name)
