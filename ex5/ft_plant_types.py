#!/usr/bin/env python3
class Plant:
    def __init__(self, na: str, hei: int, age: int) -> None:
        self.na = na
        self.hei = hei
        self.age = age


class Flower(Plant):
    def __init__(self, na: str, hei: int, age: int, color: str) -> None:
        super().__init__(na, hei, age)
        self.color = color

    def bloom(self) -> None:
        print(f"{self.na} is blooming beautifully!")


class Tree(Plant):
    def __init__(self, na: str, hei: int, age: int, diam: int) -> None:
        super().__init__(na, hei, age)
        self.diam = diam

    def provide(self) -> None:
        shade = self.diam * 1.56
        print(f"{self.na} provides {int(shade)} square meters of shade")


class Vegetable(Plant):
    def __init__(self, na: str, hei: int, age: int, sh: str, nut: str) -> None:
        super().__init__(na, hei, age)
        self.sh = sh
        self.nut = nut

    def appers_nu(self) -> None:
        print(f"{self.na} is rich in {self.nut}")


if __name__ == "__main__":
    print("=== Garden Plant Types ===")
    print()
    flr = Flower("Rose", 25, 30, "red")
    tre = Tree("Oak", 500, 1825, 50)

    print(f"{flr.na} (Flower): {flr.hei}cm, {flr.age} days, {flr.color} color")
    flr.bloom()
    print()
    print(f"{tre.na} (Tree): {tre.hei}cm, "
          f"{tre.age} days, {tre.diam}cm diameter")
    tre.provide()
    print()
    veg = Vegetable("Tomato", 80, 90, "summer", "vitamin C")
    print(f"{veg.na} (Vegetable): {veg.hei}cm, "
          f"{veg.age} days, {veg.sh} harvest")
    veg.appers_nu()
