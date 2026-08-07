from pydantic import BaseModel, ConfigDict, Field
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

class ReviewOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    release: ReleaseOut
    text: str
    created_at: datetime

class ReviewCreate(BaseModel):
    release_id: int
    text: str = Field(min_length=1)

class ListenOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    release: ReleaseOut
    listened_at: datetime
    note: str | None = None

class ListenCreate(BaseModel):
    release_id: int
    note: str | None = None