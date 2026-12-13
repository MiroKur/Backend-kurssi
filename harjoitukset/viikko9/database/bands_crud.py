from fastapi import HTTPException
from sqlmodel import Session, select

from .models import BandDb, BandIn


def get_bands(session: Session, band_name: str | None):
    query = select(BandDb)
    if band_name is not None:
        query = query.where(BandDb.name == band_name.strip())
    return session.exec(query.order_by(BandDb.id)).all()


def get_band(session: Session, band_id: int):
    band = session.get(BandDb, band_id)
    if band is None:
        raise HTTPException(404, "Bändiä ei löytynyt")
    return band


def create_band(session: Session, data: BandIn):
    band = BandDb.model_validate(data)
    session.add(band)
    session.commit()
    session.refresh(band)
    return band
