from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db
from app.models.review import Review
from app.models.release import Release
from app.schemas import ReviewOut, ReviewCreate

router = APIRouter(prefix="/reviews", tags=["reviews"])


@router.get("", response_model=list[ReviewOut])
def list_reviews(db: Session = Depends(get_db)):
    return db.query(Review).all()


@router.post("", response_model=ReviewOut,status_code=201)
def create_review(payload: ReviewCreate, db: Session = Depends(get_db)):
    release = db.query(Release).filter(Release.id == payload.release_id).first()
    if not release:
        raise HTTPException(status_code=404, detail="Release não encontrado")

    review = Review(**payload.model_dump())
    db.add(review)
    db.commit()
    db.refresh(review)
    return review