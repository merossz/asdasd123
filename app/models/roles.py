from typing import TYPE_CHECKING

from sqlalchemy import String
from sqlalchemy import Column, Integer, String, DateTime
from sqlalchemy.orm import relationship
from app.database.database import Base

if TYPE_CHECKING:
    from app.models.users import UserModel


class RoleModel(Base):
    __tablename__ = "roles"

    id = Column(Integer, primary_key=True)
    name = Column(String(50), unique=True, nullable=False)

    users = relationship("UserModel", back_populates="role")
# This file should only contain the RoleModel class definition
# The route handler should be in the API endpoints, not in the models file