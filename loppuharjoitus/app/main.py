from contextlib import asynccontextmanager

from fastapi import FastAPI

from .database.database import create_db
from .routers import books, author


@asynccontextmanager
async def lifespan(app: FastAPI):
    create_db()
    yield


app = FastAPI(title="Kirja-API", lifespan=lifespan)
app.include_router(books.router)
app.include_router(author.router)
