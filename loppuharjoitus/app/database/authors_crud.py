from fastapi import HTTPException, Response, status
from sqlmodel import Session, select

from .models import AuthorIn, AuthorDb


def get_all_authors(session: Session):
    query = select(AuthorDb)
    return session.exec(query.order_by(AuthorDb.id)).all()


def create_author(session: Session, author_in: AuthorIn):
    author = AuthorDb.model_validate(author_in)
    session.add(author)
    session.commit()
    session.refresh(author)
    return author


def get_author_by_id(session: Session, author_id: int):
    author = session.get(AuthorDb, author_id)
    if author is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
                            detail=f"Kirjailijaa {author_id} ei löydy.")
    return author


def delete_author_by_id(session: Session, author_id: int):
    author = get_author_by_id(session, author_id)
    session.delete(author)
    session.commit()
    return Response(status_code=status.HTTP_204_NO_CONTENT)
