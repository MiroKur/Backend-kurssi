"""Kenkä-API:n syöte- ja tietokantamallit."""

from sqlmodel import Field, SQLModel


class ShoeBase(SQLModel):
    """Kentät, jotka ovat yhteisiä syötteelle ja tietokantaan tallennettavalle kengälle."""

    # Valmistaja tallennetaan tässä harjoituksessa nimenä, ei viiteavaimena.
    model: str
    manufacturer: str


class ShoeIn(ShoeBase):
    """Asiakkaalta hyväksyttävät kentät uutta kenkää luotaessa."""

    pass


class ShoeOut(ShoeBase, table=True):
    """Kenkätaulu; tietokanta antaa id:n uuden rivin luonnin yhteydessä."""

    id: int | None = Field(default=None, primary_key=True)


class ManufacturerBase(SQLModel):
    """Valmistajan nimi, jota käytetään sekä syötteessä että taulussa."""

    name: str


class ManufacturerOut(ManufacturerBase, table=True):
    """Valmistajataulu yksilöllisellä tietokannan pääavaimella."""

    id: int | None = Field(default=None, primary_key=True)
