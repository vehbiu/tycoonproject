import sys, os
from time import sleep
from stats import pizzas
from utils import get_name
from random import randrange, choice, uniform
from models import Pizza, Customer
from logging import basicConfig, info, INFO
from prettytable import PrettyTable

basicConfig(
    stream=sys.stdout, level=INFO,
    format="\x1b[0m[\u001b[38;5;31m%(asctime)s\x1b[0m] \u001b[38;5;12m%(message)s\x1b[0m",
    datefmt="%H:%M:%S")

clear = lambda: print("=" * os.get_terminal_size().columns)


def store_ovw():
    info("Store Overview: ")
    info("Pizzas: ")
    print("\n".join([f"> {p!r}" for p in pizzas]))

def find_best_pizza(customer: Customer) -> Pizza:
    if customer.preffered:
        return customer.preffered
    return min(pizzas, key=lambda p: p.price)


def serve_pizza(customer: Customer = None):
    clear()
    info("New customer!")
    if not customer:
        customer = generate_customer()
    info(f"Customer: {customer.name} <${customer.money}>")
    pizza = find_best_pizza(customer)
    info(f"Best pizza: {pizza!r}")
    if not customer.can_buy(pizza):
        return info("Customer can't afford pizza")
    info("Baking pizza")
    sleep(uniform(0.2, 0.8))
    info("Serving pizza")
    customer.buy_pizza(pizza)
    info(f"Customer: {customer.name} <${customer.money}>")
    info("Pizza served")


def generate_customer(pref: Pizza = None):
    return Customer(
        name=get_name(),
        money=randrange(10, 500),
        preffered=choice(pizzas) if not pref else pref
    )


def play_day():
    customers = [generate_customer() for _ in range(randrange(10, 45))]
    table = PrettyTable(["Name", "Money", "Preffered Pizza"])
    for customer in customers:
        table.add_row([customer.name, customer.money, customer.preffered])
    info(f"\n{table}\nToday we have {len(customers)} customers")
    amount = 0
    for customer in customers:
        resp = serve_pizza(customer)
        if resp: amount += 1
    info(f"{amount} customers could afford pizza")
    info(f"{len(customers) - amount} customers couldn't afford pizza")

    # for _ in range(100):
    #     serve_pizza()


def main():
    info("Setting up")
    pizzas.append(Pizza(name="Pepperoni", price=10, toppings=[]))
    pizzas.append(Pizza(name="Cheese", price=7, toppings=[]))
    store_ovw()
    play_day()


def pasive_thread():
    while True:
        serve_pizza()



if __name__ == "__main__":
    # while True:
    #     print(generate_customer())
    # main()
    # play_day()
    main()
