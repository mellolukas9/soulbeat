from pydantic import BaseModel, ConfigDict
from datetime import datetime

class ArtistOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    name: str
    country: str | None = None

class ArtistCreate(BaseModel):
    name: str
    country: str | None = None

class ReleaseOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    title: str
    artist: ArtistOut # <- aqui: um schema Pydantic usado como tipo de outro campo

class ReleaseCreate(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    title: str
    artist_id: int

class RatingOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    release: ReleaseOut
    score: float
    created_at: datetime

class RatingCreate(BaseModel):
    release_id: int
    score: float