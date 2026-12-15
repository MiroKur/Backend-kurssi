"""Kenkätaulun tietokantaoperaatiot; HTTP-reitit kutsuvat näitä funktioita."""

from fastapi import HTTPException, Response, status
from sqlmodel import Session, select

from .models import ShoeIn, ShoeOut


def get_all_shoes(session: Session, manufacturer: str = ""):
    """Listaa kengät id-järjestyksessä ja rajaa tuloksen tarvittaessa valmistajalla."""
    query = select(ShoeOut)
    if manufacturer:
        # Tyhjä arvo tarkoittaa, ettei valmistajarajausta lisätä kyselyyn.
        query = query.where(ShoeOut.manufacturer == manufacturer)
    return session.exec(query.order_by(ShoeOut.id)).all()


def create_new_shoe(session: Session, shoe_in: ShoeIn):
    """Tallenna syöte uutena rivinä ja palauta tietokannan täyttämä id."""
    # Muunna validoitu syötemalli tietokantamalliksi.
    shoe = ShoeOut.model_validate(shoe_in)
    session.add(shoe)
    # commit tallentaa muutoksen; refresh lukee tietokannan generoiman id:n.
    session.commit()
    session.refresh(shoe)
    return shoe


def get_shoe_by_id(session: Session, shoe_id: int):
    """Hae yksi kenkä pääavaimella tai palauta API:n 404-virhe."""
    shoe = session.get(ShoeOut, shoe_id)
    if shoe is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
                            detail=f"shoe with id {shoe_id} not found.")
    return shoe


def delete_shoe_by_id(session: Session, shoe_id: int):
    """Poista olemassa oleva kenkä ja vastaa onnistumisesta tyhjällä 204:llä."""
    # Käytä samaa hakua kuin GET-reitillä, jotta puuttuva id palauttaa 404:n.
    shoe = get_shoe_by_id(session, shoe_id)
    session.delete(shoe)
    session.commit()
    return Response(status_code=status.HTTP_204_NO_CONTENT)
