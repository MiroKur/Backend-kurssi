from fastapi import HTTPException, Response, status
from sqlmodel import Session, select

from .models import ShoeIn, ShoeOut


def get_all_shoes(session: Session, manufacturer: str = ""):
    query = select(ShoeOut)
    if manufacturer:
        query = query.where(ShoeOut.manufacturer == manufacturer)
    return session.exec(query.order_by(ShoeOut.id)).all()


def create_new_shoe(session: Session, shoe_in: ShoeIn):
    shoe = ShoeOut.model_validate(shoe_in)
    session.add(shoe)
    session.commit()
    session.refresh(shoe)
    return shoe


def get_shoe_by_id(session: Session, shoe_id: int):
    shoe = session.get(ShoeOut, shoe_id)
    if shoe is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
                            detail=f"shoe with id {shoe_id} not found.")
    return shoe


def delete_shoe_by_id(session: Session, shoe_id: int):
    shoe = get_shoe_by_id(session, shoe_id)
    session.delete(shoe)
    session.commit()
    return Response(status_code=status.HTTP_204_NO_CONTENT)
