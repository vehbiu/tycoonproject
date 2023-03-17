import os
from httpx import Client
from random import choice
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


right_arrow: str = chr(187)
