from typing import TYPE_CHECKING, List

from sqlalchemy import String, Float, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.database.database import Base

if TYPE_CHECKING:
    from app.models.roles import RoleModel
    from app.models.image_url import ImageUrlModel
    from app.models.reviews import Reviews


class UserModel(Base):
    __tablename__ = "users"
    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(100), nullable=False)
    email: Mapped[str] = mapped_column(String(100), unique=True, nullable=False)
    hashed_password: Mapped[str] = mapped_column(String(300), nullable=False)

    role_id: Mapped[int] = mapped_column(ForeignKey("roles.id"), nullable=False)
    role: Mapped["RoleModel"] = relationship(back_populates="users")
    image_id: Mapped[int] = mapped_column(ForeignKey("image_url.id"), nullable=False)
    adress: Mapped[str] = mapped_column(String(100), nullable=False)

    # Обратная связь для отзывов
    reviews: Mapped[List["Reviews"]] = relationship("Reviews", back_populates="user")