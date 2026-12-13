from fastapi import APIRouter

from ..database import publications_crud as crud
from ..database.database import SessionDep
from ..database.models import PublicationIn, PublicationOut

router = APIRouter(prefix="/publications", tags=["Julkaisut"])


@router.get("", response_model=list[PublicationOut])
def get_publications(session: SessionDep):
    return crud.get_publications(session)


@router.get("/{pub_id}", response_model=PublicationOut)
def get_publication(pub_id: int, session: SessionDep):
    return crud.get_publication(session, pub_id)


@router.post("", response_model=PublicationOut, status_code=201)
def create_publication(data: PublicationIn, session: SessionDep):
    return crud.create_publication(session, data)


@router.delete("/{pub_id}", status_code=204)
def delete_publication(pub_id: int, session: SessionDep):
    crud.delete_publication(session, pub_id)
