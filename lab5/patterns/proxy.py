from abc import ABC, abstractmethod


class PriceList(ABC):
    @abstractmethod
    def price(self, ingredient: str) -> int:
        raise NotImplementedError


class SupplierPriceList(PriceList):
    def __init__(self, prices: dict[str, int]):
        self._prices = prices.copy()

    def price(self, ingredient: str) -> int:
        return self._prices[ingredient]


class PriceListProxy(PriceList):
    def __init__(self, price_list: PriceList, role: str):
        self._price_list = price_list
        self._role = role

    def price(self, ingredient: str) -> int:
        if self._role != "manager":
            raise PermissionError("Закупочный прайс доступен только управляющему")
        return self._price_list.price(ingredient)
