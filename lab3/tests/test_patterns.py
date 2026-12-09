import unittest

from patterns.abstract_factory import Dessert, ItalianMenu, JapaneseMenu, MainDish
from patterns.builder import Lunch, LunchBuilder
from patterns.factory_method import Coffee, CoffeeOrder, Tea, TeaOrder
from patterns.singleton import OrderNumbers


class PatternTests(unittest.TestCase):
    def test_singleton_shares_order_numbers(self):
        first = OrderNumbers()
        second = OrderNumbers()
        self.assertIs(first, second)
        number = first.next_number()
        self.assertEqual(second.next_number(), number + 1)

    def test_factory_method_creates_and_serves_drinks(self):
        coffee_order = CoffeeOrder()
        tea_order = TeaOrder()
        self.assertIsInstance(coffee_order.create_drink(), Coffee)
        self.assertIsInstance(tea_order.create_drink(), Tea)
        self.assertEqual(coffee_order.serve(), "Сварили кофе")
        self.assertEqual(tea_order.serve(), "Заварили чай")

    def test_abstract_factory_creates_menu_pair(self):
        for menu, main, dessert in (
            (ItalianMenu(), "Ризотто", "Тирамису"),
            (JapaneseMenu(), "Рамен", "Моти"),
        ):
            with self.subTest(menu=type(menu).__name__):
                self.assertEqual(menu.create_main(), MainDish(main))
                self.assertEqual(menu.create_dessert(), Dessert(dessert))

    def test_builder_creates_lunches_in_steps(self):
        builder = LunchBuilder().set_main("Курица").set_side("Рис")
        first_lunch = builder.add_extra("Соус").build()
        second_lunch = builder.add_extra("Салат").build()
        self.assertEqual(first_lunch, Lunch("Курица", "Рис", ("Соус",)))
        self.assertEqual(second_lunch, Lunch("Курица", "Рис", ("Соус", "Салат")))
        self.assertEqual(LunchBuilder().set_main("Рамен").build(), Lunch("Рамен", None, ()))

    def test_builder_requires_main_dish(self):
        with self.assertRaises(ValueError):
            LunchBuilder().set_side("Рис").build()
