from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db
from app.models.rating import Rating
from app.models.release import Release
from app.schemas import RatingOut, RatingCreate

router = APIRouter(prefix="/ratings", tags=["ratings"])


@router.get("", response_model=list[RatingOut])
def list_ratings(db: Session = Depends(get_db)):
    return db.query(Rating).all()


@router.post("", response_model=RatingOut, status_code=201)
def create_rating(payload: RatingCreate, db: Session = Depends(get_db)):
    release = db.query(Release).filter(Release.id == payload.release_id).first()
    if not release:
        raise HTTPException(status_code=404, detail="Release não encontrado")

    rating = Rating(**payload.model_dump())
    db.add(rating)
    db.commit()
    db.refresh(rating)
    return rating