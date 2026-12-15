"""Kirjailijataulun tietokantaoperaatiot."""

from fastapi import HTTPException, Response, status
from sqlmodel import Session, select

from .models import AuthorIn, AuthorDb


def get_all_authors(session: Session):
    """Palauta kaikki kirjailijat id-järjestyksessä."""
    query = select(AuthorDb)
    return session.exec(query.order_by(AuthorDb.id)).all()


def create_author(session: Session, author_in: AuthorIn):
    """Tallenna validoitu kirjailijasyöte ja palauta generoitu id."""
    author = AuthorDb.model_validate(author_in)
    session.add(author)
    # commit tallentaa uuden rivin; refresh päivittää Python-olion tietokannan arvoilla.
    session.commit()
    session.refresh(author)
    return author


def get_author_by_id(session: Session, author_id: int):
    """Hae kirjailija id:llä; palautusmalli voi samalla sisältää hänen kirjansa."""
    author = session.get(AuthorDb, author_id)
    if author is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
                            detail=f"Kirjailijaa {author_id} ei löydy.")
    return author


def delete_author_by_id(session: Session, author_id: int):
    """Poista kirjailija; viiteavaimen SET NULL säilyttää hänen kirjansa."""
    author = get_author_by_id(session, author_id)
    session.delete(author)
    session.commit()
    return Response(status_code=status.HTTP_204_NO_CONTENT)
