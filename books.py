from typing import Optional

from fastapi import Body, FastAPI
app = FastAPI()


BOOKS = [
    {
        "id": 1,
        "title": "The Pragmatic Programmer",
        "author": "Andrew Hunt, David Thomas",
        "year": 1999,
        "genre": "Programming",
        "available": True
    },
    {
        "id": 2,
        "title": "Clean Code",
        "author": "Robert C. Martin",
        "year": 2008,
        "genre": "Programming",
        "available": False
    },
    {
        "id": 3,
        "title": "1984",
        "author": "George Orwell",
        "year": 1949,
        "genre": "Dystopian",
        "available": True
    },
    {
        "id": 4,
        "title": "To Kill a Mockingbird",
        "author": "Harper Lee",
        "year": 1960,
        "genre": "Fiction",
        "available": True
    },
    {
        "id": 5,
        "title": "Sapiens: A Brief History of Humankind",
        "author": "Yuval Noah Harari",
        "year": 2011,
        "genre": "History",
        "available": False
    }
]

@app.get("/")
async def first_api():
    return {"message": "Hello World" }

@app.get("/books/{book_id}")
async def get_book(book_id:int):
    for book in BOOKS:
        if book["id"] == book_id:
            return book
    return None

@app.get("/books")
async def get_books(genre: Optional[str] = None):
    books_to_return = []
    if genre:
        for book in BOOKS:
            if book.get("genre").casefold() == genre.casefold():
                print(book.get("title"))
                books_to_return.append(book)
        return books_to_return
    return BOOKS

@app.post("/create")
async def create_book(new_book:dict = Body()):
    BOOKS.append(new_book)
    return {"message": "Book added", "book": new_book}

@app.get("/author/{author_name}")
async def get_author(author_name:str):
    for book in BOOKS:
        if book.get("author").casefold() == author_name.casefold():
            return book
    return None



