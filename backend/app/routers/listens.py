from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db
from app.models.listen import Listen
from app.models.release import Release
from app.schemas import ListenOut, ListenCreate

router = APIRouter(prefix="/listens", tags=["listens"])


@router.get("", response_model=list[ListenOut])
def list_listens(db: Session = Depends(get_db)):
    return db.query(Listen).all()


@router.post("", response_model=ListenOut, status_code=201)
def create_listen(payload: ListenCreate, db: Session = Depends(get_db)):
    release = db.query(Release).filter(Release.id == payload.release_id).first()
    if not release:
        raise HTTPException(status_code=404, detail="Release não encontrado")

    listen = Listen(**payload.model_dump())
    db.add(listen)
    db.commit()
    db.refresh(listen)
    return listen