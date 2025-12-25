from typing import TYPE_CHECKING, List

from sqlalchemy import String, Float, ForeignKey
from sqlalchemy import Column, Integer, String, DateTime
from sqlalchemy.orm import relationship
from app.database.database import Base

if TYPE_CHECKING:
    from app.models.roles import RoleModel
    from app.models.image_url import ImageUrlModel
    from app.models.reviews import Reviews


class UserModel(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True)
    name = Column(String(100), nullable=False)
    email = Column(String(100), unique=True, nullable=False)
    hashed_password = Column(String(300), nullable=False)

    role_id = Column(Integer, ForeignKey("roles.id"), nullable=False)
    role = relationship("RoleModel", back_populates="users")
    image_id = Column(Integer, ForeignKey("image_url.id"), nullable=False)
    adress = Column(String(100), nullable=False)

    # Обратная связь для отзывов
    reviews = relationship("Reviews", back_populates="user")