from pydantic import AliasChoices, ConfigDict, Field as InputField
from sqlmodel import Field, Relationship, SQLModel


class AuthorBase(SQLModel):
    name: str = Field(min_length=1)


class AuthorIn(AuthorBase):
    model_config = ConfigDict(str_strip_whitespace=True, extra="forbid")


class AuthorDb(AuthorBase, table=True):
    id: int | None = Field(default=None, primary_key=True)
    books: list["BookDb"] = Relationship(back_populates="author")


class AuthorOut(AuthorBase):
    id: int


class BookBase(SQLModel):
    name: str = Field(min_length=1)


class BookIn(BookBase):
    model_config = ConfigDict(str_strip_whitespace=True, extra="forbid")
    # Hyväksy myös viikon 7 pyynnöissä käytetty kentän nimi.
    author_id: int = InputField(strict=True, validation_alias=AliasChoices("author_id", "author"))


class BookDb(BookBase, table=True):
    id: int | None = Field(default=None, primary_key=True)
    author_id: int | None = Field(default=None, foreign_key="authordb.id", ondelete="SET NULL")
    author: AuthorDb | None = Relationship(back_populates="books")


class BookNoAuthor(BookBase):
    id: int


class BookOut(BookNoAuthor):
    author_id: int | None


class BookSingle(BookOut):
    author: AuthorOut | None


class AuthorSingle(AuthorOut):
    books: list[BookNoAuthor]
