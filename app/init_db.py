from app.db.db import Base, engine, SessionLocal
from app.db import crud

Base.metadata.create_all(bind=engine)

db = SessionLocal()
try:
    if not crud.get_categories(db):
        cat1 = crud.create_category(db, "Художественная литература")
        cat2 = crud.create_category(db, "Программирование")
        crud.create_book(db, "Мастер и Маргарита", "Роман Булгакова", 650.0, "", cat1.id)
        crud.create_book(db, "1984", "Роман Оруэлла", 450.0, "", cat1.id)
        crud.create_book(db, "Python для начинающих", "Учебник", 1200.0, "", cat2.id)
        crud.create_book(db, "Clean Code", "Роберт Мартин", 1500.0, "", cat2.id)
        crud.create_book(db, "Fluent Python", "Лусиану Рамальо", 1800.0, "", cat2.id)
        print("База наполнена.")
    else:
        print("База уже наполнена, пропускаю.")
finally:
    db.close()
