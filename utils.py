from httpx import Client
from random import choice

client = Client(headers={
    "User-Agent": "NameFakeAPI 1.0.0 (python-httpx/0.21.0)"
})

with open("names.txt", "r") as f:
    names = f.read().splitlines()

def get_name() -> str:
    return choice(names)
