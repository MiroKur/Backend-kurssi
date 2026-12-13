from itertools import count

from fastapi import HTTPException, Response, status

from .models import AuthorIn, AuthorDb

authors = {
    1: AuthorDb(id=1, name="Author 1"),
    2: AuthorDb(id=2, name="Author 2"),
}
# Laskuri toimii myös silloin, kun kaikki rivit on poistettu.
author_ids = count(max(authors, default=-1) + 1)


def get_all_authors():
    return list(authors.values())


def create_author(author_in: AuthorIn):
    author = AuthorDb(id=next(author_ids), **author_in.model_dump())
    authors[author.id] = author
    return author


def get_author_by_id(author_id: int):
    author = authors.get(author_id)
    if author is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
                            detail=f"Kirjailijaa {author_id} ei löydy.")
    return author


def delete_author_by_id(author_id: int):
    author = get_author_by_id(author_id)
    del authors[author.id]
    return Response(status_code=status.HTTP_204_NO_CONTENT)
