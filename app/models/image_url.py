from typing import TYPE_CHECKING, List
from sqlalchemy import String
from sqlalchemy import Column, Integer, String, DateTime
from sqlalchemy.orm import relationship
from app.database import Base

if TYPE_CHECKING:
    from app.models.reviews import Reviews


class ImageUrlModel(Base):
    __tablename__ = "image_url"
    
    id = Column(Integer, primary_key=True)
    url = Column(String(500), nullable=False)

    # Обратная связь для отзывов
    reviews = relationship("Reviews", back_populates="image")