from fastapi import FastAPI
from typing import BaseModel
from fastapi.exceptions import HTTPException

books=[
    {
        'id':1,
        'title':'The Harry Potter',
        'author':'J.K.Rowling',
        'Published_year':'1997-06-02'
    },
    {
        'id':2,
        'title':'The Jungle Book',
        'author':'Kelvin',
        'Published_year':'1995-06-01'
    },
    {
        'id':3,
        'title':'The Godzilla',
        'author':'clenin',
        'Published_year':'1991-08-18'
    },
    {
        'id':4,
        'title':'The Harry Potter 2',
        'author':'J.K.Rowling',
        'Published_year':'1998-07-08'
    },
]
app=FastAPI()
@app.get('/books')
def get_books():
    return books
@app.get('/books/{book_id}')
def get_book(book_id:int):
    for book in books:
        if book['id']==book_id:
            return book
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail=f"Book with id {book_id} not found")


class Book(BaseModel):
    id:int
    title:str
    author:str
    published_year:str
    
@app.post('/books')
def create_book(bookss:Book):
    books.append(bookss)
    return bookss