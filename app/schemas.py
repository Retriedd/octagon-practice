from pydantic import BaseModel, ConfigDict


class CategoryBase(BaseModel):
    title: str


class CategoryCreate(CategoryBase):
    pass


class Category(CategoryBase):
    model_config = ConfigDict(from_attributes=True)
    id: int


class BookBase(BaseModel):
    title: str
    description: str = ""
    price: float
    url: str = ""
    category_id: int


class BookCreate(BookBase):
    pass


class BookUpdate(BaseModel):
    title: str | None = None
    description: str | None = None
    price: float | None = None
    url: str | None = None
    category_id: int | None = None


class Book(BookBase):
    model_config = ConfigDict(from_attributes=True)
    id: int
