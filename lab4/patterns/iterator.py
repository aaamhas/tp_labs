from collections.abc import Iterable, Iterator


class MenuIterator(Iterator[str]):
    def __init__(self, dishes: tuple[str, ...]):
        self._dishes = dishes
        self._index = 0

    def __next__(self) -> str:
        if self._index >= len(self._dishes):
            raise StopIteration
        dish = self._dishes[self._index]
        self._index += 1
        return dish


class Menu:
    def __init__(self, dishes: Iterable[str]):
        self._dishes = tuple(dishes)

    def __iter__(self) -> Iterator[str]:
        return MenuIterator(self._dishes)
