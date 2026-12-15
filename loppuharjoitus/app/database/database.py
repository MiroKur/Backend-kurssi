"""Kirja-API:n SQLite-moottori, viiteavainten asetus ja istuntoriippuvuus."""

from pathlib import Path
from typing import Annotated

from fastapi import Depends
from sqlalchemy import event
from sqlmodel import SQLModel, Session, create_engine

from .models import AuthorDb, BookDb

# Tietokanta pysyy sovelluksen kansiossa riippumatta siitä, mistä komento ajetaan.
db_path = Path(__file__).with_name("books.db")
engine = create_engine(f"sqlite:///{db_path}", connect_args={"check_same_thread": False})


@event.listens_for(engine, "connect")
def enable_foreign_keys(connection, _):
    """Ota SQLite-viiteavainten tarkistus käyttöön aina uuden yhteyden alussa."""
    connection.execute("PRAGMA foreign_keys=ON")


def create_db():
    """Luo kirjailija- ja kirja-taulut; olemassa oleviin tietoihin ei kosketa."""
    SQLModel.metadata.create_all(engine, tables=[AuthorDb.__table__, BookDb.__table__])


def get_session():
    """Avaa pyyntökohtaisen istunnon ja sulje se myös virhetilanteessa."""
    with Session(engine) as session:
        yield session


# Reittien parametrina tämä riippuvuus saa FastAPIn avaamaan istunnon automaattisesti.
SessionDep = Annotated[Session, Depends(get_session)]
