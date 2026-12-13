from pathlib import Path
from typing import Annotated

from fastapi import Depends
from sqlmodel import SQLModel, Session, create_engine

from .models import ManufacturerOut, ShoeOut

db_path = Path(__file__).with_name("shoes.db")
engine = create_engine(f"sqlite:///{db_path}", connect_args={"check_same_thread": False})


def create_db():
    SQLModel.metadata.create_all(engine, tables=[ManufacturerOut.__table__, ShoeOut.__table__])


def get_session():
    with Session(engine) as session:
        yield session


SessionDep = Annotated[Session, Depends(get_session)]
