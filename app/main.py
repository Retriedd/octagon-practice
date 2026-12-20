from db.crud import get_categories, get_books

print("=== Категории ===")
for cat in get_categories():
    print(f"[{cat.id}] {cat.title}")

print("\n=== Книги ===")
for book in get_books():
    print(f"  {book.title} — {book.price} руб. (категория {book.category_id})")
