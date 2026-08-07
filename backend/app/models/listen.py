from sqlalchemy import Column, Integer, DateTime, String, ForeignKey
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func

from app.database import Base

class Listen(Base):
    __tablename__ = "listens"

    id = Column(Integer, primary_key=True, index=True)
    release_id = Column(Integer, ForeignKey("releases.id"), nullable=False)
    listened_at = Column(DateTime(timezone=True), server_default=func.now())
    note = Column(String, nullable=True)

    release = relationship("Release", back_populates="listens")