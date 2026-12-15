"""Valmistajataulun tietokantaoperaatiot."""

from fastapi import HTTPException, Response, status
from sqlmodel import Session, select

from .models import ManufacturerBase, ManufacturerOut


def get_manufacturers(session: Session, manufacturer: str = ""):
    """Listaa valmistajat id-järjestyksessä; nimi-parametri rajaa täsmähakuun."""
    query = select(ManufacturerOut)
    if manufacturer:
        query = query.where(ManufacturerOut.name == manufacturer)
    return session.exec(query.order_by(ManufacturerOut.id)).all()


def create_new_manufacturer(session: Session, manufacturer_in: ManufacturerBase):
    """Luo valmistajarivin, vahvista transaktio ja lataa generoitu id."""
    manufacturer = ManufacturerOut.model_validate(manufacturer_in)
    session.add(manufacturer)
    session.commit()
    session.refresh(manufacturer)
    return manufacturer


def get_manufacturer_by_id(session: Session, manufacturer_id: int):
    """Hae valmistaja pääavaimella ja muuta puuttuva tietue HTTP 404 -virheeksi."""
    manufacturer = session.get(ManufacturerOut, manufacturer_id)
    if manufacturer is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
                            detail=f"manufacturer with id {manufacturer_id} not found.")
    return manufacturer


def delete_manufacturer_by_id(session: Session, manufacturer_id: int):
    """Poista valmistaja; palautettava 204-vastaus ei sisällä runkoa."""
    manufacturer = get_manufacturer_by_id(session, manufacturer_id)
    session.delete(manufacturer)
    session.commit()
    return Response(status_code=status.HTTP_204_NO_CONTENT)
