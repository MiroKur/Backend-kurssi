"""Kirjailijaresurssin reitit ja kirjailijan sisältävän vastausmallin valinta."""

from fastapi import APIRouter, status
from ..database.database import SessionDep
from ..database.models import AuthorIn, AuthorOut, AuthorSingle
from ..database import authors_crud as crud

router = APIRouter(prefix="/authors", tags=["authors"])


@router.get("", response_model=list[AuthorOut])
def get_all_authors(session: SessionDep):
    """Listaa kirjailijat ilman sisäkkäistä kirjaluetteloa."""
    return crud.get_all_authors(session)


@router.post("", status_code=status.HTTP_201_CREATED, response_model=AuthorOut)
def create_author(session: SessionDep, author_in: AuthorIn):
    """Luo kirjailijan validoidusta pyynnön rungosta."""
    return crud.create_author(session, author_in)


@router.get("/{author_id}", response_model=AuthorSingle)
def get_author_by_id(session: SessionDep, author_id: int):
    """Hae yksi kirjailija; vastausmalliin sisältyvät hänen kirjansa."""
    return crud.get_author_by_id(session, author_id)


@router.delete("/{author_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_author_by_id(session: SessionDep, author_id: int):
    """Poista kirjailija ja palauta tyhjä HTTP 204 -vastaus."""
    return crud.delete_author_by_id(session, author_id)
