from abc import ABC, abstractmethod
from dataclasses import dataclass


@dataclass(frozen=True)
class MainDish:
    name: str


@dataclass(frozen=True)
class Dessert:
    name: str


class MenuFactory(ABC):
    @abstractmethod
    def create_main(self) -> MainDish:
        raise NotImplementedError

    @abstractmethod
    def create_dessert(self) -> Dessert:
        raise NotImplementedError


class ItalianMenu(MenuFactory):
    def create_main(self) -> MainDish:
        return MainDish("Ризотто")

    def create_dessert(self) -> Dessert:
        return Dessert("Тирамису")


class JapaneseMenu(MenuFactory):
    def create_main(self) -> MainDish:
        return MainDish("Рамен")

    def create_dessert(self) -> Dessert:
        return Dessert("Моти")
