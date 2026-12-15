"""Valmistajaresurssin HTTP-reitit."""

from fastapi import status, APIRouter
from ..database.database import SessionDep
from ..database.models import ManufacturerBase, ManufacturerOut
from ..database import manufacturers_crud as crud


router = APIRouter(prefix="/manufacturers", tags=["manufacturers"])


@router.get("", response_model=list[ManufacturerOut])
def get_manufacturers(session: SessionDep, manufacturer: str = ""):
    """Listaa valmistajat tai suodata niitä valmistajan nimellä."""
    return crud.get_manufacturers(session, manufacturer)


@router.post("", response_model=ManufacturerOut, status_code=status.HTTP_201_CREATED)
def create_new_manufacturer(session: SessionDep, manu_in: ManufacturerBase):
    """Tallenna uusi valmistaja ja palauta luotu resurssi 201-statuksella."""
    return crud.create_new_manufacturer(session, manu_in)


@router.get("/{manufacturer_id}", response_model=ManufacturerOut)
def get_manufacturer_by_id(session: SessionDep, manufacturer_id: int):
    """Hae yksittäinen valmistaja id:llä."""
    return crud.get_manufacturer_by_id(session, manufacturer_id)


@router.delete("/{manufacturer_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_manufacturer_by_id(session: SessionDep, manufacturer_id: int):
    """Poista valmistaja id:llä ja palauta tyhjä 204-vastaus."""
    return crud.delete_manufacturer_by_id(session, manufacturer_id)
