from contextlib import asynccontextmanager

from fastapi import FastAPI

from .database.database import create_db
from .routers import bands, publications


@asynccontextmanager
async def lifespan(app: FastAPI):
    create_db()
    yield


app = FastAPI(title="BandAPI", lifespan=lifespan)
app.include_router(bands.router)
app.include_router(publications.router)
