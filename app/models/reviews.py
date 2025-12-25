from typing import TYPE_CHECKING
from sqlalchemy import Integer, String, DateTime, ForeignKey
from sqlalchemy import Column, Integer, String, DateTime
from sqlalchemy.orm import relationship
from app.database.database import Base
from datetime import datetime

if TYPE_CHECKING:
    from app.models.purchases import PurchaseModel
    from app.models.image_url import ImageUrlModel
    from app.models.users import UserModel


class Reviews(Base):
    __tablename__ = "reviews"

    id = Column(Integer, primary_key=True, autoincrement=True)
    rating = Column(Integer)
    created_at = Column(DateTime, default=datetime.utcnow)
    purchase_id = Column(Integer, ForeignKey("purchases.id"))
    image_id = Column(Integer, ForeignKey("image_url.id"), nullable=True)
    user_id = Column(Integer, ForeignKey("users.id"))

    # Связи с другими моделями
    purchase = relationship("PurchaseModel", back_populates="reviews")
    image = relationship("ImageUrlModel", back_populates="reviews")
    user = relationship("UserModel", back_populates="reviews")