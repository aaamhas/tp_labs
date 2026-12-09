from dataclasses import dataclass


@dataclass(frozen=True)
class Lunch:
    main: str
    side: str | None
    extras: tuple[str, ...]


class LunchBuilder:
    def __init__(self):
        self._main = None
        self._side = None
        self._extras = []

    def set_main(self, main: str):
        self._main = main
        return self

    def set_side(self, side: str):
        self._side = side
        return self

    def add_extra(self, extra: str):
        self._extras.append(extra)
        return self

    def build(self) -> Lunch:
        if not self._main:
            raise ValueError("Нужно выбрать основное блюдо")
        return Lunch(self._main, self._side, tuple(self._extras))
