from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database import get_db
from app.models.release import Release
from app.schemas import ReleaseOut, ReleaseCreate

router = APIRouter(prefix="/releases", tags=["releases"])

@router.get("", response_model=list[ReleaseOut])
def list_releases(db: Session = Depends(get_db)):
    return db.query(Release).all()

@router.post("", response_model=ReleaseOut, status_code=201)
def create_release(payload: ReleaseCreate, db: Session = Depends(get_db)):
    release = Release(**payload.model_dump())
    db.add(release)
    db.commit()
    db.refresh(release)
    return release