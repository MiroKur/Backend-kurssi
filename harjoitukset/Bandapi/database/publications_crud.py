from fastapi import HTTPException
from sqlalchemy.orm import joinedload
from sqlmodel import Session, select

from .bands_crud import get_band
from .models import PublicationDb, PublicationIn


def get_publications(session: Session):
    # Haetaan myös bändit samalla kyselyllä bändien nimiä varten.
    query = select(PublicationDb).options(joinedload(PublicationDb.band))
    return session.exec(query.order_by(PublicationDb.id)).all()


def get_publication(session: Session, pub_id: int):
    publication = session.get(PublicationDb, pub_id)
    if publication is None:
        raise HTTPException(404, "Julkaisua ei löytynyt")
    return publication


def create_publication(session: Session, data: PublicationIn):
    get_band(session, data.band_id)
    publication = PublicationDb.model_validate(data)
    session.add(publication)
    session.commit()
    session.refresh(publication)
    return publication


def delete_publication(session: Session, pub_id: int):
    publication = get_publication(session, pub_id)
    session.delete(publication)
    session.commit()
