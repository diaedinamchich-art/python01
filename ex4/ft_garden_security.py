#!/usr/bin/env python3
class SecurePlant:
    def __init__(self, na: str) -> None:
        self.na = na
        self._hei = 0
        self._age = 0
        print(f"Plant created: {self.na}")

    def set_height(self, hei: int) -> None:
        if hei < 0:
            print(f"Invalid operation attempted: height {hei}cm [REJECTED]")
            print("Security: Negative height rejected")
        else:
            self._hei = hei
            print(f"Height updated: {self._hei}cm [OK]")

    def set_age(self, age: int) -> None:
        if age < 0:
            print(f"Invalid operation attempted: age {age} days [REJECTED]")
            print("Security: Negative age rejected")
        else:
            self._age = age
            print(f"Age updated: {self._age} days [OK]")

    def get_info(self) -> str:
        return f"Current plant: {self.na} ({self._hei}cm, {self._age} days)"


if __name__ == "__main__":
    print("=== Garden Security System ===")
    plant = SecurePlant("Rose")
    plant.set_height(25)
    plant.set_age(30)
    print()
    plant.set_height(-5)
    print()
    print(plant.get_info())
