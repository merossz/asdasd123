from typing import TYPE_CHECKING, List

from sqlalchemy import String, Float, ForeignKey
from sqlalchemy import Column, Integer, String, DateTime, Float
from sqlalchemy.orm import relationship
from app.database.database import Base

if TYPE_CHECKING:
    from app.models.roles import RoleModel
    from app.models.reviews import Reviews


class PurchaseModel(Base):
    __tablename__ = "purchases"
    id = Column(Integer, primary_key=True)
    name = Column(String(100), nullable=False)
    amount = Column(Float, nullable=False)
    role_id = Column(Integer, ForeignKey("roles.id"), nullable=False)

    # Обратная связь для отзывов
    reviews = relationship("Reviews", back_populates="purchase")