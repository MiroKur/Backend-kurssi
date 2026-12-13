from contextlib import asynccontextmanager

from fastapi import FastAPI

from .database.database import create_db
from .routers import shoes, manufacturers


@asynccontextmanager
async def lifespan(app: FastAPI):
    create_db()
    yield


app = FastAPI(title="Kenkä-API", lifespan=lifespan)
app.include_router(shoes.router)
app.include_router(manufacturers.router)
