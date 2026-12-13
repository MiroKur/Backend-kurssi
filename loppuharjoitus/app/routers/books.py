from fastapi import APIRouter, status
from ..database.models import BookIn, BookOut
from ..database import books_crud as crud

router = APIRouter(prefix="/books", tags=["books"])


# Swaggerissa näkyvä esimerkkivastaus molemmille 404-tilanteille.
not_found = {
    404: {
        "description": "Kirjaa ei löydy",
        "content": {"application/json": {"example": {"detail": "Kirjaa 99 ei löydy."}}},
    }
}


@router.get("", response_model=list[BookOut], summary="Listaa kirjat")
def get_all_books(author_id: int | None = None):
    return crud.get_all_books(author_id)


@router.post("", status_code=status.HTTP_201_CREATED, response_model=BookOut, summary="Lisää kirja")
def create_book(book_in: BookIn):
    return crud.create_book(book_in)


@router.get("/{book_id}", response_model=BookOut, responses=not_found, summary="Hae kirja tunnisteella")
def get_book_by_id(book_id: int):
    return crud.get_book_by_id(book_id)


@router.delete("/{book_id}", status_code=status.HTTP_204_NO_CONTENT, responses=not_found, summary="Poista kirja")
def delete_book_by_id(book_id: int):
    return crud.delete_book_by_id(book_id)
