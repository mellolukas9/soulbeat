from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database import get_db
from app.models.artist import Artist
from app.schemas import ArtistOut, ArtistCreate

router = APIRouter(prefix="/artists", tags=["artists"])

@router.get("", response_model=list[ArtistOut])
def list_artists(db: Session = Depends(get_db)):
    return db.query(Artist).all()

@router.post("", response_model=ArtistOut, status_code=201)
def create_artist(payload: ArtistCreate, db: Session = Depends(get_db)):
    existing = db.query(Artist).filter(Artist.name == payload.name).first()
    if existing:
        return existing

    artist = Artist(**payload.model_dump())
    db.add(artist)
    db.commit()
    db.refresh(artist)
    return artist