from abc import ABC, abstractmethod


class KitchenPrinter(ABC):
    @abstractmethod
    def print_order(self, order_id: int, dish: str, quantity: int) -> str:
        raise NotImplementedError


class LegacyPrinter:
    def print_line(self, line: str) -> str:
        return f"Кухня | {line}"


class PrinterAdapter(KitchenPrinter):
    def __init__(self, printer: LegacyPrinter):
        self._printer = printer

    def print_order(self, order_id: int, dish: str, quantity: int) -> str:
        line = f"№{order_id} | {dish} x{quantity}"
        return self._printer.print_line(line)
