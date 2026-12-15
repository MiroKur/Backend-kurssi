"""Käytä testissä omia tietokantoja, jotta harjoitusdata säilyy."""

from pathlib import Path
from tempfile import TemporaryDirectory
from unittest import TestCase
from unittest.mock import patch

from fastapi.testclient import TestClient
from sqlalchemy import event
from sqlmodel import create_engine

from harjoitukset.app.database import database as shoes
from harjoitukset.app.main import app as shoe_app
from loppuharjoitus.app.database import database as books
from loppuharjoitus.app.main import app as book_app


class SQLiteTest(TestCase):
    """Testaa kirja- ja kenkä-APIen pysyvyyttä erillisissä väliaikaisissa kannoissa."""

    def setUp(self):
        # Yksi väliaikainen kansio sisältää molemmat testitietokannat.
        folder = TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        for db in (books, shoes):
            # Vaihda sovelluksen moottori ennen lifespanin suorittamaa create_db-kutsua.
            path = Path(folder.name) / db.db_path.name
            engine = create_engine(f"sqlite:///{path}", connect_args={"check_same_thread": False})
            if db is books:
                # Tuotantokannan yhteyskuuntelija ei siirry testimoottoriin automaattisesti.
                event.listen(engine, "connect", books.enable_foreign_keys)
            self.addCleanup(engine.dispose)
            self.enterContext(patch.object(db, "engine", engine))

    def test_books(self):
        """Tarkista luonti, validointi, haku, poisto ja tietojen säilyminen käynnistyksissä."""
        with TestClient(book_app) as api:
            # Ensimmäinen käynnistys luo taulut ja API dokumentaation.
            self.assertEqual(api.get("/openapi.json").status_code, 200)
            author = api.post("/authors", json={"name": "Minna Canth"}).json()
            data = {"name": "Työmiehen vaimo", "author_id": author["id"]}
            result = api.post("/books", json=data)
            self.assertEqual(result.status_code, 201)
            self.assertEqual(result.json()["author"], author)
            book_id = result.json()["id"]
            self.assertEqual(api.post("/books", json=dict(data, name=" ")).status_code, 422)
            self.assertEqual(api.post("/books", json=dict(data, author_id=99)).status_code, 404)
        # Uusi TestClient käynnistää sovelluksen uudelleen samalla testikannalla.
        books.engine.dispose()
        with TestClient(book_app) as api:
            self.assertEqual(api.get("/books?author_id=1").json(), [dict(data, id=book_id)])
            self.assertEqual(api.get("/books?author_id=99").json(), [])
            self.assertEqual(api.get("/authors/1").json()["books"][0]["id"], book_id)
            self.assertEqual(api.delete("/authors/1").status_code, 204)
            self.assertIsNone(api.get(f"/books/{book_id}").json()["author_id"])
            self.assertEqual(api.delete(f"/books/{book_id}").status_code, 204)
            self.assertEqual(api.get(f"/books/{book_id}").status_code, 404)
            self.assertEqual(api.get("/authors").json(), [])

    def test_shoes(self):
        """Varmista, että kengät ja valmistajat säilyvät SQLite-tietokannassa."""
        with TestClient(shoe_app) as api:
            self.assertEqual(api.post("/manufacturers", json={"name": "Hoka"}).status_code, 201)
            data = {"model": "Speedgoat", "manufacturer": "Hoka"}
            self.assertEqual(api.post("/shoes", json=data).status_code, 201)
        shoes.engine.dispose()
        with TestClient(shoe_app) as api:
            self.assertEqual(api.get("/shoes?manufacturer=Hoka").json(), [dict(data, id=1)])
            self.assertEqual(api.get("/shoes?manufacturer=Nike").json(), [])
            self.assertEqual(api.get("/manufacturers/1").json()["name"], "Hoka")
            self.assertEqual(api.delete("/manufacturers/1").status_code, 204)
            self.assertEqual(api.get("/shoes/1").json()["model"], "Speedgoat")
            self.assertEqual(api.delete("/shoes/1").status_code, 204)
            self.assertEqual(api.get("/shoes/1").status_code, 404)
