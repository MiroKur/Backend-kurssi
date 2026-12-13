from fastapi import HTTPException, Response, status
from sqlmodel import Session, select

from .models import BookIn, BookDb, AuthorDb


def get_all_books(session: Session, author_id: int | None = None):
    query = select(BookDb)
    if author_id is not None:
        query = query.where(BookDb.author_id == author_id)
    return session.exec(query.order_by(BookDb.id)).all()


def create_book(session: Session, book_in: BookIn):
    if session.get(AuthorDb, book_in.author_id) is None:
        raise HTTPException(status_code=404, detail="Kirjailijaa ei löydy.")
    book = BookDb.model_validate(book_in)
    session.add(book)
    session.commit()
    session.refresh(book)
    return book


def get_book_by_id(session: Session, book_id: int):
    book = session.get(BookDb, book_id)
    if book is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
                            detail=f"Kirjaa {book_id} ei löydy.")
    return book


def delete_book_by_id(session: Session, book_id: int):
    book = get_book_by_id(session, book_id)
    session.delete(book)
    session.commit()
    return Response(status_code=status.HTTP_204_NO_CONTENT)
