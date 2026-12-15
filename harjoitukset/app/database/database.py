"""Kenkä-API:n SQLite-tietokannan polku, moottori ja istuntoriippuvuus."""

from pathlib import Path
from typing import Annotated, cast

from fastapi import Depends
from sqlalchemy import Table, inspect
from sqlmodel import SQLModel, Session, create_engine

from .models import ManufacturerOut, ShoeOut

# Tietokanta sijoitetaan samaan kansioon tämän moduulin kanssa.
db_path = Path(__file__).with_name("shoes.db")
# check_same_thread=False sallii FastAPI/SQLite-kutsujen käytön eri säikeissä.
engine = create_engine(f"sqlite:///{db_path}", connect_args={"check_same_thread": False})


def create_db():
    """Luo mallien taulut, jos niitä ei vielä ole; olemassa olevia ei tyhjennetä."""
    # inspect.local_table on tyyppitetty yleiseksi FromClauseksi, vaikka nämä ovat taulumalleja.
    tables = [cast(Table, inspect(model).local_table) for model in (ManufacturerOut, ShoeOut)]
    SQLModel.metadata.create_all(engine, tables=tables)


def get_session():
    """Tarjoa yksi sulkeutuva tietokantaistunto yhden HTTP-pyynnön ajaksi."""
    with Session(engine) as session:
        yield session


# FastAPI tunnistaa Annotated-tyypistä istunnon riippuvuutena reittifunktioille.
SessionDep = Annotated[Session, Depends(get_session)]
