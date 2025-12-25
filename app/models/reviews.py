from typing import TYPE_CHECKING
from sqlalchemy import Integer, String, DateTime, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.database.database import Base
from datetime import datetime

if TYPE_CHECKING:
    from app.models.purchases import PurchaseModel
    from app.models.image_url import ImageUrlModel
    from app.models.users import UserModel


class Reviews(Base):
    __tablename__ = "reviews"

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    rating: Mapped[int] = mapped_column(Integer)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)
    purchase_id: Mapped[int] = mapped_column(ForeignKey("purchases.id"))
    image_id: Mapped[int] = mapped_column(ForeignKey("image_url.id"), nullable=True)
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id"))

    # Связи с другими моделями
    purchase: Mapped["PurchaseModel"] = relationship("PurchaseModel", back_populates="reviews")
    image: Mapped["ImageUrlModel"] = relationship("ImageUrlModel", back_populates="reviews")
    user: Mapped["UserModel"] = relationship("UserModel", back_populates="reviews")