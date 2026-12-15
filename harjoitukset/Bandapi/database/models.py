"""BandAPI:n validointimallit, tietokantataulut ja HTTP-vastausten muodot."""

from pydantic import field_validator
from sqlmodel import Field, Relationship, SQLModel


class Named(SQLModel):
    """Yhteinen nimi-kenttä; validoija siistii välilyönnit jo syötettä lukiessa."""

    name: str

    @field_validator("name")
    @classmethod
    def validate_name(cls, value: str) -> str:
        """Hylkää tyhjäksi jäävä nimi ja palauta muuten reunaväleistä siistitty arvo."""
        if not value.strip():
            raise ValueError("Anna nimi")
        return value.strip()


class BandIn(Named):
    """Bändin syöte: perustamisvuosi on valinnainen, jos se annetaan se rajataan."""

    year_of_foundation: int | None = Field(default=None, ge=1, le=9999)


class BandDb(BandIn, table=True):
    """Bänditaulu; releases-suhteen kautta voidaan lukea bändin julkaisut."""

    id: int | None = Field(default=None, primary_key=True)
    releases: list["PublicationDb"] = Relationship(back_populates="band")


class PublicationIn(Named):
    """Julkaisun syöte, joka vaatii kelvollisen vuosiluvun ja bänditunnisteen."""

    release_year: int = Field(ge=1, le=9999)
    band_id: int = Field(gt=0)


class PublicationDb(PublicationIn, table=True):
    """Julkaisutaulu, jonka band_id viittaa omistavaan bändiin."""

    id: int | None = Field(default=None, primary_key=True)
    band_id: int = Field(foreign_key="banddb.id")
    band: BandDb = Relationship(back_populates="releases")

    @property
    def band_name(self) -> str:
        """Tarjoa bändin nimi vastausta varten ilman erillistä tallennettua kopiota."""
        return self.band.name


# Vastausmallit rajaavat, mitä kustakin hausta palautetaan.
class BandSummary(SQLModel):
    """Bändilistan kevyt rivi, jossa ei ole sisäkkäisiä julkaisuita."""

    id: int
    name: str


class Release(SQLModel):
    """Bändin sisäisessä julkaisulistassa näkyvät perustiedot."""

    id: int
    name: str
    release_year: int


class BandSingle(BandSummary):
    """Yhden bändin vastaus: lisätiedot ja sen julkaisut."""

    year_of_foundation: int | None
    releases: list[Release]


class PublicationOut(Release):
    """Julkaisun vastaus: julkaisun tiedot sekä bändin tunniste ja nimi."""

    band_id: int
    band_name: str
