from itertools import count

from fastapi import HTTPException, Response, status

from .models import ShoeIn, ShoeOut

shoes = {
    0: ShoeOut(id=0, model="Speedgoat 5", manufacturer="Hoka"),
    1: ShoeOut(id=1, model="Air Zoom", manufacturer="Nike"),
    2: ShoeOut(id=2, model="Speedgoat 4", manufacturer="Hoka"),
}
# Laskuri toimii myös silloin, kun kaikki rivit on poistettu.
shoe_ids = count(max(shoes, default=-1) + 1)


def get_all_shoes(manufacturer: str = ""):
    if manufacturer:
        return [item for item in shoes.values() if item.manufacturer == manufacturer]
    return list(shoes.values())


def create_new_shoe(shoe_in: ShoeIn):
    shoe = ShoeOut(id=next(shoe_ids), **shoe_in.model_dump())
    shoes[shoe.id] = shoe
    return shoe


def get_shoe_by_id(shoe_id: int):
    shoe = shoes.get(shoe_id)
    if shoe is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
                            detail=f"shoe with id {shoe_id} not found.")
    return shoe


def delete_shoe_by_id(shoe_id: int):
    shoe = get_shoe_by_id(shoe_id)
    del shoes[shoe.id]
    return Response(status_code=status.HTTP_204_NO_CONTENT)
