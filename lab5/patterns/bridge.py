from abc import ABC, abstractmethod


class Channel(ABC):
    @abstractmethod
    def format_message(self, message: str) -> str:
        raise NotImplementedError


class SmsChannel(Channel):
    def format_message(self, message: str) -> str:
        return f"SMS: {message}"


class EmailChannel(Channel):
    def format_message(self, message: str) -> str:
        return f"Тема письма: Заказ в кафе\n{message}"


class OrderNotice(ABC):
    def __init__(self, channel: Channel):
        self._channel = channel

    @abstractmethod
    def message(self, order_id: int) -> str:
        raise NotImplementedError

    def render(self, order_id: int) -> str:
        return self._channel.format_message(self.message(order_id))


class ReadyNotice(OrderNotice):
    def message(self, order_id: int) -> str:
        return f"Заказ №{order_id} готов"


class CancelledNotice(OrderNotice):
    def message(self, order_id: int) -> str:
        return f"Заказ №{order_id} отменён"
