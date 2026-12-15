"""Kirjailijoiden ja kirjojen syöte-, tietokanta- ja vastausmallit."""

from pydantic import AliasChoices, ConfigDict, Field as InputField
from sqlmodel import Field, Relationship, SQLModel


class AuthorBase(SQLModel):
    """Kirjailijamallien yhteinen nimi; tyhjät arvot hylätään pituusrajalla."""

    name: str = Field(min_length=1)


class AuthorIn(AuthorBase):
    """POST-pyynnön kirjailijasyöte: siisti välilyönnit ja hylkää ylimääräiset kentät."""

    model_config = ConfigDict(str_strip_whitespace=True, extra="forbid")


class AuthorDb(AuthorBase, table=True):
    """Tietokantataulu; suhde tarjoaa kirjailijalta hänen kirjansa."""

    id: int | None = Field(default=None, primary_key=True)
    books: list["BookDb"] = Relationship(back_populates="author")


class AuthorOut(AuthorBase):
    """Yksinkertainen kirjailijavastaus ilman sisällytettyä kirjaluetteloa."""

    id: int


class BookBase(SQLModel):
    """Kirjan yhteiset kentät; tietokannan tunniste ei tule asiakkaalta."""

    name: str = Field(min_length=1)


class BookIn(BookBase):
    """POST-pyynnön syöte. Hyväksyy myös vanhan author-kentänimen."""

    model_config = ConfigDict(str_strip_whitespace=True, extra="forbid")
    # Hyväksy myös viikon 7 pyynnöissä käytetty kentän nimi.
    author_id: int = InputField(strict=True, validation_alias=AliasChoices("author_id", "author"))


class BookDb(BookBase, table=True):
    """Kirjataulu; kirjailijan poisto asettaa vierasavaimen NULL-arvoksi."""

    id: int | None = Field(default=None, primary_key=True)
    author_id: int | None = Field(default=None, foreign_key="authordb.id", ondelete="SET NULL")
    author: AuthorDb | None = Relationship(back_populates="books")


class BookNoAuthor(BookBase):
    """Kirjan suppea vastaus ilman tietoa kirjailijasta."""

    id: int


class BookOut(BookNoAuthor):
    """Kirjalistaus sisältää kirjailijan tunnisteen mutta ei koko kirjailijaoliota."""

    author_id: int | None


class BookSingle(BookOut):
    """Yksittäisen kirjan vastaus liittää mukaan kirjailijan tiedot, jos niitä on."""

    author: AuthorOut | None


class AuthorSingle(AuthorOut):
    """Yksittäisen kirjailijan vastaus sisältää hänen kirjojensa suppean listan."""

    books: list[BookNoAuthor]
