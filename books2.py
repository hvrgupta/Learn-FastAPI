from typing import Optional

from fastapi import FastAPI
from pydantic import BaseModel, Field

app = FastAPI()

class Book(BaseModel):
    id: int
    title: str
    author: str
    description: str
    rating: int

    def __init__(self, id: int, title: str, author: str, description: str, rating: int, /, **data: Any):
        super().__init__(**data)
        self.id = id
        self.title = title
        self.author = author
        self.description = description
        self.rating = rating

class BookRequest(BaseModel):
    title: str = Field(min_length=3, max_length=100)
    author: str = Field(min_length=3)
    description: str = Field(min_length=3, max_length=100)
    rating: int = Field(gt=0, lt=6)

BOOKS = [
    Book(1, 'Comp Sci', 'Roby', 'Intro to Computer Science', 5),
    Book(2, 'Math', 'Alice', 'Advanced Mathematics', 3),
    Book(3, 'Physics', 'Bob', 'Quantum Physics', 4),
    Book(4, 'History', 'Eve', 'World History Overview', 2),
    Book(5, 'Biology', 'Charlie', 'Human A', 3),
]

@app.get("/books")
async def read_books():
    return BOOKS

@app.post("/create-book")
async def create_book(book_request: BookRequest):
    new_id = find_book_id()
    new_book = Book(id=new_id,**book_request.model_dump())
    BOOKS.append(new_book)
    return new_book

def find_book_id():
    if len(BOOKS) > 0:
        return BOOKS[-1].id + 1
    else:
        return 1