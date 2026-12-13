from pathlib import Path
from typing import Annotated

from fastapi import Depends
from sqlalchemy import event
from sqlmodel import SQLModel, Session, create_engine

from .models import AuthorDb, BookDb

db_path = Path(__file__).with_name("books.db")
engine = create_engine(f"sqlite:///{db_path}", connect_args={"check_same_thread": False})


@event.listens_for(engine, "connect")
def enable_foreign_keys(connection, _):
    connection.execute("PRAGMA foreign_keys=ON")


def create_db():
    SQLModel.metadata.create_all(engine, tables=[AuthorDb.__table__, BookDb.__table__])


def get_session():
    with Session(engine) as session:
        yield session


SessionDep = Annotated[Session, Depends(get_session)]
