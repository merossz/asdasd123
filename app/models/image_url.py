from typing import TYPE_CHECKING, List
from sqlalchemy import String
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.database import Base

if TYPE_CHECKING:
    from app.models.reviews import Reviews


class ImageUrlModel(Base):
    __tablename__ = "image_url"
    
    id: Mapped[int] = mapped_column(primary_key=True)
    url: Mapped[str] = mapped_column(String(500), nullable=False)

    # Обратная связь для отзывов
    reviews: Mapped[List["Reviews"]] = relationship("Reviews", back_populates="image")