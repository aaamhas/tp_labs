from patterns.chain_of_responsibility import OrderSupport, PaymentSupport
from patterns.iterator import Menu
from patterns.strategy import Courier, Delivery, Pickup


def main():
    delivery = Delivery(Pickup())
    print(f"Самовывоз — {delivery.price(4)} руб.")
    delivery.set_strategy(Courier())
    print(f"Доставка на 4 км — {delivery.price(4)} руб.")

    support = OrderSupport(PaymentSupport())
    for topic in ("статус заказа", "возврат денег", "режим работы"):
        department = support.handle(topic) or "Нет подходящего отдела"
        print(f"{topic} — {department}")

    print("Меню")
    for dish in Menu(("Ризотто", "Рамен", "Тирамису")):
        print(dish)


if __name__ == "__main__":
    main()
