"""Kirjataulun tietokantaoperaatiot ja sovelluksen virhetilanteet."""

from fastapi import HTTPException, Response, status
from sqlmodel import Session, select

from .models import BookIn, BookDb, AuthorDb


def get_all_books(session: Session, author_id: int | None = None):
    """Listaa kirjat tunnistejärjestyksessä ja suodata haluttaessa kirjailijan mukaan."""
    query = select(BookDb)
    if author_id is not None:
        # Tarkista None erikseen, jotta myös kelvollinen tunniste 0 toimii suodattimena.
        query = query.where(BookDb.author_id == author_id)
    return session.exec(query.order_by(BookDb.id)).all()


def create_book(session: Session, book_in: BookIn):
    """Varmista kirjailijan olemassaolo ja tallenna vasta sitten uusi kirja."""
    # Selkeä 404 kertoo asiakkaalle viitevirheestä ennen tietokantaan tallennusta.
    if session.get(AuthorDb, book_in.author_id) is None:
        raise HTTPException(status_code=404, detail="Kirjailijaa ei löydy.")
    book = BookDb.model_validate(book_in)
    session.add(book)
    # commit kirjoittaa rivin; refresh hakee tietokannan antaman pääavaimen.
    session.commit()
    session.refresh(book)
    return book


def get_book_by_id(session: Session, book_id: int):
    """Hae kirja pääavaimella tai ilmoita 404, jos tunnistetta ei löydy."""
    book = session.get(BookDb, book_id)
    if book is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
                            detail=f"Kirjaa {book_id} ei löydy.")
    return book


def delete_book_by_id(session: Session, book_id: int):
    """Poista kirja ja palauta HTTP 204 ilman vastausrunkoa."""
    book = get_book_by_id(session, book_id)
    session.delete(book)
    session.commit()
    return Response(status_code=status.HTTP_204_NO_CONTENT)
