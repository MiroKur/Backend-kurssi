from fastapi import FastAPI
from .routers import books, author

app = FastAPI(
    title="Kirja-API",
    description="Kokeile pyyntöjä Try it out -painikkeella. Kirjat säilyvät muistissa palvelimen uudelleenkäynnistykseen asti.",
)
app.include_router(books.router)
app.include_router(author.router)
