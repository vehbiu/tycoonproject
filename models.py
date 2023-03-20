from pydantic import BaseModel, validator
from typing import List

class Rating(BaseModel):
    rating: int

    @validator("rating")
    def out_of_100(cls, rating):
        if not (0 <= rating <= 100):
            raise ValueError("Rating must be between 1 and 100")
        return rating

    def __repr__(self) -> str:
        return f"{self.rating}/100"
    __str__ = __repr__


class Topping(BaseModel):
    name: str
    taste_rating: Rating

    def __repr__(self) -> str:
        return f"{self.name} Topping ({self.taste_rating})"
    __str__ = __repr__


class Pizza(BaseModel):
    name: str
    price: float | int
    toppings: List[Topping]

    def __repr__(self) -> str:
        return f"{self.name} Pizza <${self.price}> <{len(self.toppings)} tops>"

    __str__ = __repr__

class Customer(BaseModel):
    name: str
    money: float | int
    preffered: Pizza | None

    def can_buy(self, pizza: Pizza) -> bool:
        return self.money >= pizza.price

    def buy_pizza(self, pizza: Pizza) -> Pizza:
        if self.money < pizza.price:
            raise ValueError("Customer can't afford pizza")
        self.money -= pizza.price
        return pizza

    def __repr__(self) -> str:
        return f"{self.name} <${self.money}>"


class Wallet(BaseModel):
    money: float

    def add(self, money: float):
        self.money += float(money)
    
    def remove(self, money: float):
        self.money -= float(money)

    def __repr__(self) -> str:
        return f"${self.money}"

    __str__ = __repr__


if __name__ == "__main__":
    a = Rating(rating=101)
    print(a)
