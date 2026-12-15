"""Bändiresurssin HTTP-reitit."""

from fastapi import APIRouter

from ..database import bands_crud as crud
from ..database.database import SessionDep
from ..database.models import BandIn, BandSingle, BandSummary

router = APIRouter(prefix="/bands", tags=["Bändit"])


@router.get("", response_model=list[BandSummary])
def get_bands(session: SessionDep, band_name: str | None = None):
    """Listaa bändit tai rajaa tuloksen valinnaisella nimellä."""
    return crud.get_bands(session, band_name)


@router.get("/{band_id}", response_model=BandSingle)
def get_band(band_id: int, session: SessionDep):
    """Palauta yksittäisen bändin täydet tiedot julkaisulistoineen."""
    return crud.get_band(session, band_id)


@router.post("", response_model=BandSingle, status_code=201)
def create_band(data: BandIn, session: SessionDep):
    """Luo bändi pyynnön rungosta ja palauta uusi resurssi 201-statuksella."""
    return crud.create_band(session, data)
