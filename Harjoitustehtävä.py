"""Vanha käynnistyspolku loppuharjoituksen kirja-API:lle.

Varsinainen toteutus sijaitsee paketissa ``loppuharjoitus.app``. Tuomalla
``app``-olion tähän moduuliin vanhat käynnistys- ja tuontipolut säilyvät.
"""

from loppuharjoitus.app.main import app

# Rajaa moduulin tarkoitettu julkinen rajapinta FastAPI-sovellukseen.
__all__ = ["app"]
