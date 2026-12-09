from abc import ABC, abstractmethod


class Drink(ABC):
    @abstractmethod
    def prepare(self) -> str:
        raise NotImplementedError


class Coffee(Drink):
    def prepare(self) -> str:
        return "Сварили кофе"


class Tea(Drink):
    def prepare(self) -> str:
        return "Заварили чай"


class DrinkOrder(ABC):
    @abstractmethod
    def create_drink(self) -> Drink:
        raise NotImplementedError

    def serve(self) -> str:
        drink = self.create_drink()
        return drink.prepare()


class CoffeeOrder(DrinkOrder):
    def create_drink(self) -> Drink:
        return Coffee()


class TeaOrder(DrinkOrder):
    def create_drink(self) -> Drink:
        return Tea()
