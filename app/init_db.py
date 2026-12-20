from db.db import Base, engine
from db.crud import create_category, create_book

Base.metadata.create_all(bind=engine)  # создаёт таблицы, если их нет

cat1 = create_category("Художественная литература")
cat2 = create_category("Программирование")

create_book("Мастер и Маргарита", "Роман Булгакова", 650.0, "", cat1.id)
create_book("1984", "Роман Оруэлла", 450.0, "", cat1.id)
create_book("Python для начинающих", "Учебник", 1200.0, "", cat2.id)
create_book("Clean Code", "Роберт Мартин", 1500.0, "", cat2.id)
create_book("Fluent Python", "Лусиану Рамальо", 1800.0, "", cat2.id)

print("База наполнена.")
