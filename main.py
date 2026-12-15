"""Vanha käynnistyspolku harjoitusten kenkä-API:lle.

Varsinainen toteutus sijaitsee paketissa ``harjoitukset.app``. Tämän
tuontiolion ansiosta myös vanha komento ``uvicorn main:app`` toimii.
"""

from harjoitukset.app.main import app

# Näytä FastAPI-sovellus tämän moduulin julkisena rajapintana.
__all__ = ["app"]
