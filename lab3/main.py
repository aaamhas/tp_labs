from patterns.abstract_factory import ItalianMenu, JapaneseMenu
from patterns.builder import LunchBuilder
from patterns.factory_method import CoffeeOrder, TeaOrder
from patterns.singleton import OrderNumbers


def main():
    first = OrderNumbers()
    second = OrderNumbers()
    print(f"Singleton. Номера заказов {first.next_number()} и {second.next_number()}")

    print("Factory Method.")
    for order in (CoffeeOrder(), TeaOrder()):
        print(order.serve())

    print("Abstract Factory.")
    for menu in (ItalianMenu(), JapaneseMenu()):
        print(f"{menu.create_main().name} и {menu.create_dessert().name}")

    lunch = LunchBuilder().set_main("Курица").set_side("Рис").add_extra("Соус").build()
    print(f"Builder. {lunch.main}, {lunch.side}, {', '.join(lunch.extras)}")


if __name__ == "__main__":
    main()
