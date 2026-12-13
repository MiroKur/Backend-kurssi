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


class AuthorBase(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True, extra="forbid")
    name: str = Field(min_length=1)


class AuthorIn(AuthorBase):
    pass


class AuthorDb(AuthorBase):
    id: int
