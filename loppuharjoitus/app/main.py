"""Kirja-API:n käynnistys: tietokannan alustus ja reitittimien rekisteröinti."""

from contextlib import asynccontextmanager

from fastapi import FastAPI

from .database.database import create_db
from .routers import books, author


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Luo puuttuvat tietokantataulut ennen kuin sovellus alkaa palvella pyyntöjä."""
    create_db()
    yield


# Kirjojen ja kirjailijoiden reitit pysyvät erillisinä moduuleina.
app = FastAPI(title="Kirja-API", lifespan=lifespan)
app.include_router(books.router)
app.include_router(author.router)
