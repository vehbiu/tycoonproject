import sys, time
from stats import pizzas, cash, lvl, toppings
from utils import get_name, NamedAction, clear, inp, right_arrow as ra, calc_top_price, load_toppings
from random import randrange, choice, uniform
from models import Pizza, Customer, Topping, Rating
from logging import basicConfig, info, INFO
from typing import Dict
from prettytable import PrettyTable

basicConfig(
    stream=sys.stdout, level=INFO,
    format="\x1b[0m[\u001b[38;5;31m%(asctime)s\x1b[0m] \u001b[38;5;12m%(message)s\x1b[0m",
    datefmt="%H:%M:%S")


def store_ovw():
    info("Store Overview: ")
    info("Pizzas: ")
    print("\n".join([f"{ra} {p!r}" for p in pizzas]))
    info(f"Cash: {cash}")
    info(f"Level: {lvl}")


def find_best_pizza(customer: Customer) -> Pizza:
    if customer.preffered:
        return customer.preffered
    return min(pizzas, key=lambda p: p.price)


def serve_pizza(customer: Customer = None):
    global cash
    clear()
    info("New customer!")
    if not customer:
        customer = generate_customer()
    info(f"Customer: {customer.name} <${customer.money}>")
    pizza = find_best_pizza(customer)
    info(f"Best pizza: {pizza!r}")
    if not customer.can_buy(pizza):
        info("Customer can't afford pizza")
        return False
    info("Baking pizza")
    time.sleep(uniform(0.2, 0.8))
    info("Serving pizza")
    customer.buy_pizza(pizza)
    cash += pizza.price
    info(f"Customer: {customer.name} <${customer.money}>")
    info("Pizza served")
    clear()
    return True


def generate_customer(pref: Pizza = None):
    return Customer(
        name=get_name(),
        money=round(uniform(10, 35), 2),
        preffered=choice(pizzas) if not pref else pref
    )


def play_day():
    customers = [generate_customer() for _ in range(randrange(10, 45))]
    table = PrettyTable(["Name", "Money", "Preffered Pizza"])
    for customer in customers:
        table.add_row([customer.name, customer.money, customer.preffered])
    info(f"\n{table}\nToday we have {len(customers)} customers")
    inp("Press enter to start day")
    amount = 0
    for customer in customers:
        resp = serve_pizza(customer)
        if resp: amount += 1
    info(f"{amount} customers could afford pizza")
    info(f"{len(customers) - amount} customers couldn't afford pizza")


def purchase_topping():
    global cash
    info("Purchasing Topping")
    info("Current Toppings: ")
    print("\n".join([f"{ra} {top}" for top in toppings]))
    name = inp("What is the name of the topping?")
    rating = inp("What is the taste rating of the topping? (1/100)", int)
    price: float = calc_top_price(name, rating)
    if not inp(f"This topping will cost ${price}, are you sure? (y/n)").lower() == "y":
        return info("Not buying price")
    if cash < price:
        return info("Not enough cash")
    cash -= price
    toppings.append(Topping(name=name, taste_rating=Rating(rating=rating)))
    inp("Topping bought, press enter to continue")


def purchase_pizza():
    global cash
    info("Purchasing Pizza")
    info("Current Pizzas: ")
    print("\n".join([f"{ra} {piz}" for piz in pizzas]))
    name = inp("What is the name of the pizza?")
    price = inp("What is the price of the pizza?", float)
    toppings = list([
        i.strip() for i in inp("What are the toppings of the pizza? (comma separated)").split(",")])
    buy_price = (price * 5) + (len(toppings) * 2)
    if not inp(f"This pizza will cost ${buy_price}, are you sure? (y/n)").lower() == "y":
        return info("Not buying price")
    if cash < price:
        return info("Not enough cash")
    cash -= buy_price
    pizzas.append(Pizza(name=name, price=price, toppings=load_toppings(toppings)))
    inp("Pizza bought, press enter to continue")


def purchase_items():
    info("Current Shop Details:")
    print("Pizzas:\n{t}".format(
        t="\n".join([f"{ra} {piz}" for piz in pizzas])))
    print("Toppings:\n{t}".format(
        t="\n".join([f"{ra} {top}" for top in toppings])))
    actions: Dict[int, NamedAction] = {
        1: NamedAction("Purchase Pizzas", purchase_pizza),
        2: NamedAction("Purchase Toppings", purchase_topping)
    }

    info("Pick one of the items to purchase")
    for num, act in actions.items():
        print(f"{ra} {num}.) {act}")
    actions[inp("Which action do you want?", int)].run()


def show_actions():
    info("Here are the actions you can do: ")
    actions: Dict[int, NamedAction] = {
        1: NamedAction("Show overview", store_ovw),
        2: NamedAction("Purchase Items", purchase_items),
        3: NamedAction("Next day", play_day)
    }

    for num, act in actions.items():
        print(f"{ra} {num}.) {act}")
    
    resp: str = inp("Which action do you want?", int)
    actions[resp].run()


def main():
    info("Setting up")
    pizzas.append(Pizza(name="Pepperoni", price=10, toppings=[]))
    pizzas.append(Pizza(name="Cheese", price=7, toppings=[]))
    toppings.append(Topping(name="Pepperoni", 
                            taste_rating=Rating(rating=95)))
    while True:
        show_actions()



if __name__ == "__main__":
    # while True:
    #     print(generate_customer())
    # main()
    # play_day()
    main()
