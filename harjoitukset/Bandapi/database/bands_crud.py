"""Bändien lukemisen ja tallentamisen tietokantaoperaatiot."""

from fastapi import HTTPException
from sqlmodel import Session, select

from .models import BandDb, BandIn


def get_bands(session: Session, band_name: str | None):
    """Listaa bändit id-järjestyksessä ja hae haluttaessa tarkalla nimellä."""
    query = select(BandDb)
    if band_name is not None:
        # Nimi siistitään samalla tavoin kuin mallin validoinnissa.
        query = query.where(BandDb.name == band_name.strip())
    return session.exec(query.order_by(BandDb.id)).all()


def get_band(session: Session, band_id: int):
    """Hae bändi pääavaimella tai ilmoita asiakkaalle 404-virhe."""
    band = session.get(BandDb, band_id)
    if band is None:
        raise HTTPException(404, "Bändiä ei löytynyt")
    return band


def create_band(session: Session, data: BandIn):
    """Muunna validoitu pyyntö tietokantariviksi ja tallenna se."""
    band = BandDb.model_validate(data)
    session.add(band)
    # commit tallentaa uuden bändin; refresh hakee tietokannan antaman id:n.
    session.commit()
    session.refresh(band)
    return band
