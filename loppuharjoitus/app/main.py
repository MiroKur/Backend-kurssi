"""Kirja-API. Käynnistä komennolla python -m uvicorn loppuharjoitus.app.main:app --reload."""

from itertools import count

from fastapi import FastAPI, HTTPException, Response, status
from pydantic import BaseModel, ConfigDict, Field


# Yhteiset kentät määritellään vain kerran. Pydantic poistaa reunavälit
# ennen pituuden tarkistusta, joten pelkät välilyönnit eivät kelpaa.
class BookBase(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True, extra="forbid")
    name: str = Field(min_length=1, examples=["Book4"])
    author: int = Field(strict=True, examples=[1], description="Kirjoittajan tunniste")


# POST-pyynnön malli perii yhteiset kentät. Asiakas ei saa antaa id:tä.
class BookIn(BookBase):
    pass


# Vastauksessa on lisäksi palvelimen luoma tunniste.
class BookOut(BookBase):
    id: int = Field(examples=[3])


app = FastAPI(
    title="Kirja-API",
    description="Kokeile pyyntöjä Try it out -painikkeella. Kirjat säilyvät muistissa palvelimen uudelleenkäynnistykseen asti.",
)

# Sanakirjan avain on kirjan id. Poistaminen ei muuta muiden kirjojen id:itä.
books = {
    0: BookOut(id=0, name="Book1", author=1),
    1: BookOut(id=1, name="Book2", author=2),
    2: BookOut(id=2, name="Book3", author=1),
}

# Laskuri aloittaa suurinta avainta seuraavasta luvusta.
# Jos alkudataa ei ole, default=-1 antaa ensimmäiseksi id:ksi 0.
book_ids = count(max(books, default=-1) + 1)

# Swaggerissa näkyvä esimerkkivastaus molemmille 404-tilanteille.
not_found = {
    404: {
        "description": "Kirjaa ei löydy",
        "content": {"application/json": {"example": {"detail": "Kirjaa 99 ei löydy."}}},
    }
}


@app.get("/books", response_model=list[BookOut], summary="Listaa kirjat")
def get_all_books(author_id: int | None = None):
    """GET /books listaa kaikki kirjat. GET /books?author_id=1 hakee kirjoittajan 1 kirjat."""
    # None tarkoittaa, että käyttäjä jätti kyselyparametrin antamatta.
    if author_id is None:
        return list(books.values())

    # BookOut on olio, joten kenttään viitataan muodossa book.author.
    # Jos kirjoittajalla ei ole kirjoja, palautetaan tyhjä lista.
    return [book for book in books.values() if book.author == author_id]


@app.post("/books", response_model=BookOut, status_code=status.HTTP_201_CREATED,
          summary="Lisää kirja")
def create_book(book_in: BookIn):
    """Anna kirjan nimi ja kirjoittajan numeerinen tunniste. Puuttuva tai tyhjä kenttä aiheuttaa virheen 422."""
    # next ottaa seuraavan tunnisteen myös kaikkien kirjojen poistamisen jälkeen.
    # model_dump muuttaa mallin sanakirjaksi ja ** purkaa sen nimetyiksi argumenteiksi.
    book = BookOut(id=next(book_ids), **book_in.model_dump())
    books[book.id] = book
    return book


@app.get("/books/{book_id}", response_model=BookOut, responses=not_found,
         summary="Hae kirja tunnisteella")
def get_book_by_id(book_id: int):
    """Kokeile GET /books/0. FastAPI tarkistaa, että tunniste on kokonaisluku."""
    # get palauttaa None, jos avainta ei ole. HTTPException keskeyttää pyynnön.
    book = books.get(book_id)
    if book is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
                            detail=f"Kirjaa {book_id} ei löydy.")
    return book


@app.delete("/books/{book_id}", status_code=status.HTTP_204_NO_CONTENT,
            responses=not_found, summary="Poista kirja tunnisteella")
def delete_book_by_id(book_id: int):
    """DELETE /books/0 poistaa kirjan 0. Uusi poisto samalla id:llä palauttaa 404."""
    # pop poistaa kirjan ja palauttaa sen. Oletusarvo None estää KeyError-virheen.
    removed = books.pop(book_id, None)
    if removed is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
                            detail=f"Kirjaa {book_id} ei löydy.")
    # 204 tarkoittaa onnistumista ilman vastausrunkoa.
    return Response(status_code=status.HTTP_204_NO_CONTENT)
