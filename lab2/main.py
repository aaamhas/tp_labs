from abc import ABC, abstractmethod


class GameObject:
    def __init__(self, object_id: int, name: str, x: int, y: int):
        self._id = object_id
        self._name = name
        self._x = x
        self._y = y

    def getId(self) -> int:
        return self._id

    def getName(self) -> str:
        return self._name

    def getX(self) -> int:
        return self._x

    def getY(self) -> int:
        return self._y


class Unit(GameObject):
    def __init__(self, object_id: int, name: str, x: int, y: int, hp: float):
        super().__init__(object_id, name, x, y)
        self._hp = max(0.0, float(hp))

    def isAlive(self) -> bool:
        return self._hp > 0

    def getHp(self) -> float:
        return self._hp

    def receiveDamage(self, damage: float) -> None:
        if damage < 0:
            raise ValueError("Damage cannot be negative")
        self._hp = max(0.0, self._hp - damage)


class Building(GameObject):
    def __init__(self, object_id: int, name: str, x: int, y: int, built: bool = True):
        super().__init__(object_id, name, x, y)
        self._built = built

    def isBuilt(self) -> bool:
        return self._built


class Attacker(ABC):
    @abstractmethod
    def attack(self, unit: Unit) -> None:
        raise NotImplementedError


class Moveable(ABC):
    @abstractmethod
    def move(self, x: int, y: int) -> None:
        raise NotImplementedError


class Archer(Unit, Attacker, Moveable):
    def __init__(
        self, object_id: int, name: str, x: int, y: int, hp: float, damage: float
    ):
        super().__init__(object_id, name, x, y, hp)
        self._damage = damage

    def attack(self, unit: Unit) -> None:
        if self.isAlive():
            unit.receiveDamage(self._damage)

    def move(self, x: int, y: int) -> None:
        if self.isAlive():
            self._x = x
            self._y = y


class Fort(Building, Attacker):
    def __init__(
        self, object_id: int, name: str, x: int, y: int, damage: float,
        built: bool = True
    ):
        super().__init__(object_id, name, x, y, built)
        self._damage = damage

    def attack(self, unit: Unit) -> None:
        if self.isBuilt():
            unit.receiveDamage(self._damage)


class MobileHouse(Building, Moveable):
    def move(self, x: int, y: int) -> None:
        self._x = x
        self._y = y


MobileHome = MobileHouse


if __name__ == "__main__":
    archer = Archer(1, "Лучник", 0, 0, hp=30, damage=12)
    fort = Fort(2, "Крепость", 3, 1, damage=20)
    house = MobileHouse(3, "Дом на колёсах", 2, 4)
    target = Unit(4, "Страж", 2, 1, hp=30)

    archer.move(1, 1)
    house.move(4, 4)
    print(f"{archer.getName()} переместился в ({archer.getX()}, {archer.getY()})")
    print(f"{house.getName()} переместился в ({house.getX()}, {house.getY()})")
    for attacker in (archer, fort):
        attacker.attack(target)
        print(f"После атаки «{attacker.getName()}» у цели {target.getHp():g} HP")
