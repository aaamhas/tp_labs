from abc import ABC, abstractmethod


class DeliveryStrategy(ABC):
    @abstractmethod
    def price(self, distance_km: int) -> int:
        raise NotImplementedError


class Pickup(DeliveryStrategy):
    def price(self, distance_km: int) -> int:
        return 0


class Courier(DeliveryStrategy):
    def price(self, distance_km: int) -> int:
        return 100 + 25 * distance_km


class Delivery:
    def __init__(self, strategy: DeliveryStrategy):
        self._strategy = strategy

    def set_strategy(self, strategy: DeliveryStrategy) -> None:
        self._strategy = strategy

    def price(self, distance_km: int) -> int:
        if distance_km < 0:
            raise ValueError("Расстояние должно быть неотрицательным")
        return self._strategy.price(distance_km)
