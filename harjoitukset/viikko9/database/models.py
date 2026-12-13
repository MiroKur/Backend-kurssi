from pydantic import field_validator
from sqlmodel import Field, Relationship, SQLModel


class Named(SQLModel):
    name: str

    @field_validator("name")
    @classmethod
    def validate_name(cls, value: str) -> str:
        if not value.strip():
            raise ValueError("Anna nimi")
        return value.strip()


class BandIn(Named):
    year_of_foundation: int | None = Field(default=None, ge=1, le=9999)


class BandDb(BandIn, table=True):
    id: int | None = Field(default=None, primary_key=True)
    releases: list["PublicationDb"] = Relationship(back_populates="band")


class PublicationIn(Named):
    release_year: int = Field(ge=1, le=9999)
    band_id: int = Field(gt=0)


class PublicationDb(PublicationIn, table=True):
    id: int | None = Field(default=None, primary_key=True)
    band_id: int = Field(foreign_key="banddb.id")
    band: BandDb = Relationship(back_populates="releases")

    @property
    def band_name(self) -> str:
        return self.band.name


# Vastausmallit rajaavat, mitä kustakin hausta palautetaan.
class BandSummary(SQLModel):
    id: int
    name: str


class Release(SQLModel):
    id: int
    name: str
    release_year: int


class BandSingle(BandSummary):
    year_of_foundation: int | None
    releases: list[Release]


class PublicationOut(Release):
    band_id: int
    band_name: str
