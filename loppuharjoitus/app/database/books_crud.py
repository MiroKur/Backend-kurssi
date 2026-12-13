from itertools import count

from fastapi import HTTPException, Response, status

from .models import BookIn, BookOut

books = {
    0: BookOut(id=0, name="Book1", author=1),
    1: BookOut(id=1, name="Book2", author=2),
    2: BookOut(id=2, name="Book3", author=1),
}
# Laskuri toimii myös silloin, kun kaikki rivit on poistettu.
book_ids = count(max(books, default=-1) + 1)


def get_all_books(author_id: int | None = None):
    if author_id is not None:
        return [item for item in books.values() if item.author == author_id]
    return list(books.values())


def create_book(book_in: BookIn):
    book = BookOut(id=next(book_ids), **book_in.model_dump())
    books[book.id] = book
    return book


def get_book_by_id(book_id: int):
    book = books.get(book_id)
    if book is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
                            detail=f"Kirjaa {book_id} ei löydy.")
    return book


def delete_book_by_id(book_id: int):
    book = get_book_by_id(book_id)
    del books[book.id]
    return Response(status_code=status.HTTP_204_NO_CONTENT)
