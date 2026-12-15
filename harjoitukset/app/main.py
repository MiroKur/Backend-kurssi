"""Kenkä-API:n sovelluksen käynnistys ja reitittimien kokoaminen."""

from contextlib import asynccontextmanager

from fastapi import FastAPI

from .database.database import create_db
from .routers import shoes, manufacturers


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Luo puuttuvat tietokantataulut sovelluksen käynnistyessä."""
    create_db()
    # FastAPI jatkaa käynnistyksen jälkeen tähän asti ja käynnistää palvelimen.
    yield


# Lifespan varmistaa tietokannan alustuksen ennen ensimmäisiä pyyntöjä.
app = FastAPI(title="Kenkä-API", lifespan=lifespan)
# Reitittimet pitävät kenkien ja valmistajien HTTP-toiminnot erillään.
app.include_router(shoes.router)
app.include_router(manufacturers.router)
