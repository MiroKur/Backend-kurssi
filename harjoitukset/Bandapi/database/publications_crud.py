"""Julkaisujen tietokantaoperaatiot ja bändisuhteen lataaminen."""

from fastapi import HTTPException
from sqlalchemy.orm import joinedload
from sqlmodel import Session, select

from .bands_crud import get_band
from .models import PublicationDb, PublicationIn


def get_publications(session: Session):
    """Listaa julkaisut id-järjestyksessä ja lataa bändit samalla kyselyllä."""
    # joinedload estää erillisen kyselyn jokaisen julkaisun bändinimeä varten.
    query = select(PublicationDb).options(joinedload(PublicationDb.band))
    return session.exec(query.order_by(PublicationDb.id)).all()


def get_publication(session: Session, pub_id: int):
    """Hae yksittäinen julkaisu id:llä tai palauta 404, jos sitä ei ole."""
    publication = session.get(PublicationDb, pub_id)
    if publication is None:
        raise HTTPException(404, "Julkaisua ei löytynyt")
    return publication


def create_publication(session: Session, data: PublicationIn):
    """Tarkista ensin viitattu bändi, ja tallenna julkaisu vasta tarkistuksen jälkeen."""
    get_band(session, data.band_id)
    publication = PublicationDb.model_validate(data)
    session.add(publication)
    # Tallenna julkaisu ja lataa sille syntynyt pääavain.
    session.commit()
    session.refresh(publication)
    return publication


def delete_publication(session: Session, pub_id: int):
    """Poista julkaisu ja tallenna muutos tietokantaan."""
    publication = get_publication(session, pub_id)
    session.delete(publication)
    session.commit()
