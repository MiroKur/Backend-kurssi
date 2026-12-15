"""BandAPI:n käynnistys, tietokannan alustus ja HTTP-reitittimet."""

from contextlib import asynccontextmanager

from fastapi import FastAPI

from .database.database import create_db
from .routers import bands, publications


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Luo SQLite-taulut ennen ensimmäisen pyynnön käsittelyä."""
    create_db()
    yield


# Bändien ja julkaisujen reitit on jaettu omiin moduuleihinsa.
app = FastAPI(title="BandAPI", lifespan=lifespan)
app.include_router(bands.router)
app.include_router(publications.router)
