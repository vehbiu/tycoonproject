from pydantic import BaseModel, validator
from typing import List

class Rating(BaseModel):
    rating: int

    @validator("rating")
    def out_of_100(cls, rating):
        if not (0 <= rating <= 100):
            raise ValueError("Rating must be between 1 and 100")
        return rating


class Topping(BaseModel):
    name: str
    taste_rating: Rating


class Pizza(BaseModel):
    name: str
    price: float | int
    toppings: List[Topping]

    def __repr__(self):
        return f"{self.name} Pizza <${self.price}> <{len(self.toppings)} tops>"


class Customer(BaseModel):
    name: str
    money: float | int
    preffered: Pizza | None


if __name__ == "__main__":
    a = Rating(rating=101)
    print(a)
