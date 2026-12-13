from itertools import count

from fastapi import HTTPException, Response, status

from .models import ManufacturerBase, ManufacturerOut

manufacturers = {
    0: ManufacturerOut(id=0, name="Hoka"),
    1: ManufacturerOut(id=1, name="Nike"),
}
# Laskuri toimii myös silloin, kun kaikki rivit on poistettu.
manufacturer_ids = count(max(manufacturers, default=-1) + 1)


def get_manufacturers(manufacturer: str = ""):
    if manufacturer:
        return [item for item in manufacturers.values() if item.name == manufacturer]
    return list(manufacturers.values())


def create_new_manufacturer(manufacturer_in: ManufacturerBase):
    manufacturer = ManufacturerOut(id=next(manufacturer_ids), **manufacturer_in.model_dump())
    manufacturers[manufacturer.id] = manufacturer
    return manufacturer


def get_manufacturer_by_id(manufacturer_id: int):
    manufacturer = manufacturers.get(manufacturer_id)
    if manufacturer is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
                            detail=f"manufacturer with id {manufacturer_id} not found.")
    return manufacturer


def delete_manufacturer_by_id(manufacturer_id: int):
    manufacturer = get_manufacturer_by_id(manufacturer_id)
    del manufacturers[manufacturer.id]
    return Response(status_code=status.HTTP_204_NO_CONTENT)
