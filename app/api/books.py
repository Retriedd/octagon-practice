from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app import schemas
from app.db import crud
from app.db.db import get_db

router = APIRouter(prefix="/books", tags=["books"])


@router.get("/", response_model=list[schemas.Book])
def list_books(category_id: int | None = None, title: str | None = None,
               db: Session = Depends(get_db)):
    return crud.get_books(db, category_id, title)


@router.get("/{book_id}", response_model=schemas.Book)
def get_book(book_id: int, db: Session = Depends(get_db)):
    book = crud.get_book(db, book_id)
    if not book:
        raise HTTPException(status_code=404, detail="Book not found")
    return book


@router.post("/", response_model=schemas.Book, status_code=201)
def create_book(payload: schemas.BookCreate, db: Session = Depends(get_db)):
    if not crud.get_category(db, payload.category_id):
        raise HTTPException(status_code=404, detail="Category not found")
    return crud.create_book(db, payload.title, payload.description,
                            payload.price, payload.url, payload.category_id)


@router.put("/{book_id}", response_model=schemas.Book)
def update_book(book_id: int, payload: schemas.BookUpdate, db: Session = Depends(get_db)):
    book = crud.update_book(db, book_id, payload.model_dump(exclude_unset=True))
    if not book:
        raise HTTPException(status_code=404, detail="Book not found")
    return book


@router.delete("/{book_id}", status_code=204)
def delete_book(book_id: int, db: Session = Depends(get_db)):
    if not crud.delete_book(db, book_id):
        raise HTTPException(status_code=404, detail="Book not found")
