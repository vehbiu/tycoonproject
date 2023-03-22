# Pizza Tycoon
A small pizza shop game that runs in the terminal: serve customers each day, earn cash, and buy new pizzas and toppings.

![Demo: running a day and buying a new pizza](docs/demo.gif)

## Screenshots
Start of a day, with the list of customers:

![A new day with 12 customers](docs/new-day.png)

Buying a new pizza and checking the store:

![Buying a pizza and the store overview](docs/buy-pizza.png)

## Features
- Menu with three actions: store overview, purchase items, next day
- The shop starts with a Pepperoni and a Cheese pizza and no cash
- Each day brings 10 to 44 customers with random names and $10 to $35 to spend, shown in a table
- Each customer wants one pizza and buys it if they can afford it; the money goes to the shop
- Buy new pizzas (cost: price x 5, plus $2 per topping) and new toppings (cost based on name length and taste rating)
- Pizzas, toppings, ratings and customers are Pydantic models; ratings are checked to be between 0 and 100
- Timestamped, colored log output

## Built with
- Python 3.10+
- Pydantic
- PrettyTable

## Running it
```
pip install prettytable pydantic httpx
python main.py
```
Run it from the project folder (it reads `Data/names.txt`). Press Ctrl+C to quit.
