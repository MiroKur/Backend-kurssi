"""BandAPI:n tietokantapolku, SQLite-moottori ja istuntoriippuvuus."""

from pathlib import Path
from typing import Annotated

from fastapi import Depends
from sqlmodel import Session, SQLModel, create_engine

# Sijoita kanta Bandapi-kansioon riippumatta nykyisestä työhakemistosta.
db_path = Path(__file__).resolve().parent.parent / "bands.db"
# SQLite-yhteyttä voi käyttää FastAPI:n eri säikeistä tämän asetuksen kanssa.
engine = create_engine(f"sqlite:///{db_path}", connect_args={"check_same_thread": False})


def create_db():
    """Luo kaikille rekisteröidyille SQLModel-tauluille tietokantataulut."""
    SQLModel.metadata.create_all(engine)


def get_session():
    """Avaa pyyntökohtaisen istunnon ja sulje se, kun pyyntö on käsitelty."""
    with Session(engine) as session:
        yield session


# FastAPI injektoi istunnon reittifunktioon tämän tyypitetyn riippuvuuden avulla.
SessionDep = Annotated[Session, Depends(get_session)]
