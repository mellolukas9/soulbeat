from fastapi import FastAPI

from app import models  # noqa: F401 - garante que todos os models sejam registrados
from app.routers import artists, releases, ratings

app = FastAPI(title="soulbeat")

app.include_router(artists.router)
app.include_router(releases.router)
app.include_router(ratings.router)

@app.get("/health")
def health():
    return {"status": "ok"}