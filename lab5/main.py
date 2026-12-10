from patterns.adapter import LegacyPrinter, PrinterAdapter
from patterns.bridge import CancelledNotice, EmailChannel, ReadyNotice, SmsChannel
from patterns.proxy import PriceListProxy, SupplierPriceList


def main():
    prices = SupplierPriceList({"рис": 90, "кофе": 450})
    manager = PriceListProxy(prices, "manager")
    print(f"Прокси. Закупочная цена риса — {manager.price('рис')} руб.")
    try:
        PriceListProxy(prices, "guest").price("рис")
    except PermissionError as error:
        print(error)

    print("Мост.")
    for channel in (SmsChannel(), EmailChannel()):
        print(ReadyNotice(channel).render(12))
        print(CancelledNotice(channel).render(13))

    printer = PrinterAdapter(LegacyPrinter())
    print("Адаптер.")
    print(printer.print_order(12, "Ризотто", 2))


if __name__ == "__main__":
    main()
