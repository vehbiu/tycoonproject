import os
from typing import List
from httpx import Client
from random import choice
from stats import toppings
from dataclasses import dataclass

client = Client(headers={
    "User-Agent": "NameFakeAPI 1.0.0 (python-httpx/0.21.0)"
})

with open("Data/names.txt", "r") as f:
    names = f.read().splitlines()

def get_name() -> str:
    return choice(names)


@dataclass
class NamedAction:
    name: str
    target: str

    def run(self) -> callable:
        return self.target()
    
    def __repr__(self) -> str:
        return self.name
    __str__ = __repr__

clear = lambda: print("=" * os.get_terminal_size().columns)

def inp(question: str, rtype: callable = None) -> str:
    rtype = rtype or str
    print(f"(?) {question}")
    return rtype(input("> "))



def calc_top_price(name: str, rating: int) -> float:
    return (len(name) * rating) / 2


def load_toppings(tops: List[str]):
    out = []
    for item in tops:
        for topping in toppings:
            if topping.name.lower() == item.lower():
                out.append(topping)
    
    return out


right_arrow: str = chr(187)

if __name__ == "__main__":
    while True:
        print(calc_top_price(
            inp(""), inp("Rating", int)
        ))
