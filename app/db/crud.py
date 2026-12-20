from db.db import SessionLocal
from db.models import Book, Category


def create_category(title: str) -> Category:
    session = SessionLocal()
    try:
        cat = Category(title=title)
        session.add(cat)
        session.commit()
        session.refresh(cat)
        return cat
    finally:
        session.close()


def get_categories() -> list[Category]:
    session = SessionLocal()
    try:
        return session.query(Category).all()
    finally:
        session.close()


def create_book(title: str, description: str, price: float,
                url: str, category_id: int) -> Book:
    session = SessionLocal()
    try:
        book = Book(title=title, description=description,
                    price=price, url=url, category_id=category_id)
        session.add(book)
        session.commit()
        session.refresh(book)
        return book
    finally:
        session.close()


def get_books() -> list[Book]:
    session = SessionLocal()
    try:
        return session.query(Book).all()
    finally:
        session.close()


def update_book(book_id: int, price: float) -> Book | None:
    session = SessionLocal()
    try:
        book = session.query(Book).filter(Book.id == book_id).first()
        if book:
            book.price = price
            session.commit()
            session.refresh(book)
        return book
    finally:
        session.close()


def delete_book(book_id: int) -> bool:
    session = SessionLocal()
    try:
        book = session.query(Book).filter(Book.id == book_id).first()
        if book:
            session.delete(book)
            session.commit()
            return True
        return False
    finally:
        session.close()
