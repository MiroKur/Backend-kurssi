"""Kirjaresurssin reitit, suodatusparametri ja OpenAPI-vastausmallit."""

from fastapi import APIRouter, status
from ..database.database import SessionDep
from ..database.models import BookIn, BookOut, BookSingle
from ..database import books_crud as crud

router = APIRouter(prefix="/books", tags=["books"])


# Swaggerissa näkyvä esimerkkivastaus sekä haun että poiston 404-tilanteelle.
not_found = {
    404: {
        "description": "Kirjaa ei löydy",
        "content": {"application/json": {"example": {"detail": "Kirjaa 99 ei löydy."}}},
    }
}


@router.get("", response_model=list[BookOut], summary="Listaa kirjat")
def get_all_books(session: SessionDep, author_id: int | None = None):
    """Listaa kaikki kirjat tai rajaa tuloksen kirjailijan tunnisteella."""
    return crud.get_all_books(session, author_id)


@router.post("", status_code=status.HTTP_201_CREATED, response_model=BookSingle, summary="Lisää kirja")
def create_book(session: SessionDep, book_in: BookIn):
    """Luo kirjan ja palauttaa 201-statuksella myös kirjailijan tiedot."""
    return crud.create_book(session, book_in)


@router.get("/{book_id}", response_model=BookSingle, responses=not_found, summary="Hae kirja tunnisteella")
def get_book_by_id(session: SessionDep, book_id: int):
    """Palauta yksittäinen kirja kirjailijatietoineen tai dokumentoitu 404."""
    return crud.get_book_by_id(session, book_id)


@router.delete("/{book_id}", status_code=status.HTTP_204_NO_CONTENT, responses=not_found, summary="Poista kirja")
def delete_book_by_id(session: SessionDep, book_id: int):
    """Poista kirja id:llä; virheellinen tai puuttuva id palauttaa 404:n."""
    return crud.delete_book_by_id(session, book_id)
