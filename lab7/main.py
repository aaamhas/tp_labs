from decimal import Decimal

from sqlalchemy import select
from sqlalchemy.orm import Session

from models import Category, Product, create_database


def create_category(session: Session, name: str) -> Category:
    category = Category(name=name)
    session.add(category)
    session.flush()
    return category


def create_product(
    session: Session, name: str, price: Decimal, category_id: int
) -> Product:
    product = Product(name=name, price=price, category_id=category_id)
    session.add(product)
    session.flush()
    return product


def products_by_category(session: Session, category_id: int) -> list[Product]:
    query = select(Product).where(Product.category_id == category_id).order_by(Product.id)
    return list(session.scalars(query))


def change_product_category(session: Session, product_id: int, category_id: int) -> None:
    product = session.get(Product, product_id)
    if product is None:
        raise ValueError(f"Продукт {product_id} не найден")
    category = session.get(Category, category_id)
    if category is None:
        raise ValueError(f"Категория {category_id} не найдена")
    product.category = category
    session.flush()


def delete_category(session: Session, category_id: int) -> None:
    category = session.get(Category, category_id)
    if category is None:
        raise ValueError(f"Категория {category_id} не найдена")
    session.delete(category)
    session.flush()


def show_products(session: Session, category_id: int) -> None:
    for product in products_by_category(session, category_id):
        print(f"{product.name} — {product.price:.2f} руб.")


def main():
    engine = create_database()
    with Session(engine) as session, session.begin():
        drinks = create_category(session, "Напитки")
        breakfast = create_category(session, "Завтраки")
        coffee = create_product(session, "Кофе", Decimal("150.00"), drinks.id)
        create_product(session, "Чай", Decimal("90.00"), drinks.id)
        create_product(session, "Тост", Decimal("120.50"), breakfast.id)
        drinks_id, breakfast_id, coffee_id = drinks.id, breakfast.id, coffee.id

    with Session(engine) as session, session.begin():
        print("Напитки")
        show_products(session, drinks_id)
        change_product_category(session, coffee_id, breakfast_id)
        delete_category(session, drinks_id)

    with Session(engine) as session:
        print("Завтраки после переноса кофе и удаления категории «Напитки»")
        show_products(session, breakfast_id)
        print(f"Товаров в удалённой категории: {len(products_by_category(session, drinks_id))}")
    engine.dispose()


if __name__ == "__main__":
    main()
