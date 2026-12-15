"""BandAPI:n HTTP-testit eristetyllä, automaattisesti poistuvalla testikannalla."""

from pathlib import Path
from tempfile import TemporaryDirectory
from unittest import TestCase
from unittest.mock import patch

from fastapi.testclient import TestClient
from sqlmodel import create_engine

from .database import database
from .main import app


class BandApiTests(TestCase):
    """Tarkista onnistuneet pyynnöt sekä tärkeimmät virhepolut reittien kautta."""

    def setUp(self):
        # Testikanta luodaan tilapäiseen kansioon, jotta oikeaa bands.db:tä ei muuteta.
        folder = self.enterContext(TemporaryDirectory())
        engine = create_engine(f"sqlite:///{Path(folder) / 'test.db'}")
        self.addCleanup(engine.dispose)
        # Korvaa tuotannon moottori ennen TestClientin käynnistämää lifespan-vaihetta.
        self.enterContext(patch.object(database, "engine", engine))
        self.client = self.enterContext(TestClient(app))

    def test_bands(self):
        """Varmista bändin luonti, listaus, nimitarkka suodatus ja tyhjä hakutulos."""
        c = self.client
        response = c.post("/bands", json={"name": "Muse"})
        self.assertEqual(response.status_code, 201)
        self.assertEqual(response.json(), {
            "id": 1, "name": "Muse", "year_of_foundation": None, "releases": []
        })
        c.post("/bands", json={"name": "Queen", "year_of_foundation": 1970})
        bands = [{"id": 1, "name": "Muse"}, {"id": 2, "name": "Queen"}]
        self.assertEqual(c.get("/bands").json(), bands)
        self.assertEqual(c.get("/bands?band_name=Queen").json(), bands[1:])
        self.assertEqual(c.get("/bands?band_name=Unknown").json(), [])

    def test_publications(self):
        """Testaa julkaisun luonti, bändisuhteen vastaukset, poisto ja 404."""
        c = self.client
        band = {"name": "Nightwish", "year_of_foundation": 1996}
        c.post("/bands", json=band)
        release = {"name": "Oceanborn", "release_year": 1998}
        response = c.post("/publications", json={**release, "band_id": 1})
        expected = {**release, "id": 1, "band_id": 1, "band_name": "Nightwish"}
        self.assertEqual(response.status_code, 201)
        self.assertEqual(response.json(), expected)
        self.assertEqual(c.get("/publications").json(), [expected])
        self.assertEqual(c.get("/publications/1").json(), expected)
        self.assertEqual(c.get("/bands/1").json(), {
            **band, "id": 1, "releases": [{**release, "id": 1}]
        })
        deleted = c.delete("/publications/1")
        self.assertEqual(deleted.status_code, 204)
        self.assertEqual(deleted.content, b"")
        self.assertEqual(c.get("/bands/1").json()["releases"], [])
        self.assertEqual(c.get("/publications/1").status_code, 404)

    def test_errors(self):
        """Varmista, että puuttuvat tunnisteet ja virheelliset syötteet saavat virheet."""
        c = self.client
        self.assertEqual(c.get("/bands/99").status_code, 404)
        self.assertEqual(c.delete("/publications/99").status_code, 404)
        self.assertEqual(c.post("/bands", json={"name": " "}).status_code, 422)
        data = {"name": "Oceanborn", "release_year": 1998, "band_id": 99}
        self.assertEqual(c.post("/publications", json=data).status_code, 404)
        self.assertEqual(c.get("/publications").json(), [])
