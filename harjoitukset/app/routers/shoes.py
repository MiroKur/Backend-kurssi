"""Kenkäresurssin HTTP-reitit ja niiden pyyntö-/vastausmallit."""

from fastapi import APIRouter, status

from ..database import shoes_crud
from ..database.database import SessionDep
from ..database.models import ShoeOut, ShoeIn

router = APIRouter(prefix="/shoes", tags=["shoes"])


@router.get("", response_model=list[ShoeOut])
def get_all_shoes(session: SessionDep, manufacturer: str = ""):
    """Palauta kaikki kengät tai rajaa tulos valmistajan tarkalla nimellä."""
    return shoes_crud.get_all_shoes(session, manufacturer)


@router.post("", status_code=status.HTTP_201_CREATED, response_model=ShoeOut)
def create_new_shoe(session: SessionDep, shoe_in: ShoeIn):
    """Luo kenkä; 201 kertoo, että uusi resurssi tallennettiin."""
    return shoes_crud.create_new_shoe(session, shoe_in)


@router.get("/{shoe_id}", response_model=ShoeOut)
def get_shoe_by_id(session: SessionDep, shoe_id: int):
    """Palauta id:llä yksilöity kenkä tai CRUD-kerroksen ilmoittama 404."""
    return shoes_crud.get_shoe_by_id(session, shoe_id)


@router.delete("/{shoe_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_shoe_by_id(session: SessionDep, shoe_id: int):
    """Poista kenkä; onnistuminen palautuu tyhjänä 204-vastauksena."""
    return shoes_crud.delete_shoe_by_id(session, shoe_id)
