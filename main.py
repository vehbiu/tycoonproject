import sys
from stats import pizzas
from utils import get_name
from random import randrange, choice
from models import Pizza, Customer
from logging import basicConfig, info, INFO

basicConfig(
    stream=sys.stdout, level=INFO,
    format="\u001b[38;5;$69m[\x1b[0m%(asctime)s\u001b[38;5;$69m]\x1b[0m %(message)s",
    datefmt="%H:%M:%S")

info("Test")


def store_ovw():
    info("Store Overview: ")
    info("Pizzas: ")
    print("\n".join([f"> {p!r}" for p in pizzas]))

def find_best_pizza(customer: Customer) -> Pizza:
    if customer.preffered:
        return customer.preffered
    return min(pizzas, key=lambda p: p.price)


def serve_pizza(customer: Customer = None):
    info("New customer!")
    if not customer:
        customer = generate_customer()
    info(f"Customer: {customer.name} <${customer.money}>")
    pizza = find_best_pizza(customer)
    info(f"Best pizza: {pizza!r}")
    if customer.money < pizza.price:
        info("Customer can't afford pizza")
        return
    info("Serving pizza")
    customer.money -= pizza.price
    info(f"Customer: {customer.name} <${customer.money}>")
    info("Pizza served")


def generate_customer(pref: Pizza = None):
    return Customer(
        name=get_name(),
        money=randrange(10, 500),
        preffered=choice(pizzas) if not pref else pref
    )


def main():
    info("Setting up")
    pizzas.append(Pizza(name="Pepperoni", price=10, toppings=[]))
    pizzas.append(Pizza(name="Cheese", price=7, toppings=[]))
    store_ovw()
    serve_pizza()


def pasive_thread():
    while True:
        serve_pizza()



if __name__ == "__main__":
    # while True:
    #     print(generate_customer())
    main()
