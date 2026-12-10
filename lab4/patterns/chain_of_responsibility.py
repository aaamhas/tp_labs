from __future__ import annotations

from abc import ABC, abstractmethod


class SupportHandler(ABC):
    def __init__(self, next_handler: SupportHandler | None = None):
        self._next = next_handler

    @abstractmethod
    def _handle(self, topic: str) -> str | None:
        raise NotImplementedError

    def handle(self, topic: str) -> str | None:
        result = self._handle(topic)
        if result is not None:
            return result
        if self._next is not None:
            return self._next.handle(topic)
        return None


class OrderSupport(SupportHandler):
    def _handle(self, topic: str) -> str | None:
        if topic in ("статус заказа", "отмена заказа"):
            return "Отдел заказов"
        return None


class PaymentSupport(SupportHandler):
    def _handle(self, topic: str) -> str | None:
        if topic in ("оплата", "возврат денег"):
            return "Отдел оплаты"
        return None
