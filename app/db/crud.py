from sqlalchemy.orm import Session

from app.db.models import Book, Category


def create_category(db: Session, title: str) -> Category:
    cat = Category(title=title)
    db.add(cat)
    db.commit()
    db.refresh(cat)
    return cat


def get_categories(db: Session, title: str | None = None) -> list[Category]:
    q = db.query(Category)
    if title:
        q = q.filter(Category.title.ilike(f"%{title}%"))
    return q.all()


def get_category(db: Session, category_id: int) -> Category | None:
    return db.query(Category).filter(Category.id == category_id).first()


def update_category(db: Session, category_id: int, title: str) -> Category | None:
    cat = get_category(db, category_id)
    if cat:
        cat.title = title
        db.commit()
        db.refresh(cat)
    return cat


def delete_category(db: Session, category_id: int) -> bool:
    cat = get_category(db, category_id)
    if cat:
        db.delete(cat)
        db.commit()
        return True
    return False


def create_book(db: Session, title: str, description: str, price,
                url: str, category_id: int) -> Book:
    book = Book(title=title, description=description,
                price=price, url=url, category_id=category_id)
    db.add(book)
    db.commit()
    db.refresh(book)
    return book


def get_books(db: Session, category_id: int | None = None,
              title: str | None = None) -> list[Book]:
    q = db.query(Book)
    if category_id is not None:
        q = q.filter(Book.category_id == category_id)
    if title:
        q = q.filter(Book.title.ilike(f"%{title}%"))
    return q.all()


def get_book(db: Session, book_id: int) -> Book | None:
    return db.query(Book).filter(Book.id == book_id).first()


def update_book(db: Session, book_id: int, data: dict) -> Book | None:
    book = get_book(db, book_id)
    if book:
        for key, value in data.items():
            if value is not None:
                setattr(book, key, value)
        db.commit()
        db.refresh(book)
    return book


def delete_book(db: Session, book_id: int) -> bool:
    book = get_book(db, book_id)
    if book:
        db.delete(book)
        db.commit()
        return True
    return False
