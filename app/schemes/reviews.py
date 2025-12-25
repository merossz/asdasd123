from pydantic import BaseModel
from typing import Optional
from datetime import datetime


class SReviewAdd(BaseModel):
    rating: int
    purchase_id: int
    image_id: Optional[int] = None
    user_id: int


class SReviewGet(SReviewAdd):
    id: int
    created_at: datetime


class SReviewUpdate(BaseModel):
    rating: Optional[int] = None
    purchase_id: Optional[int] = None
    image_id: Optional[int] = None
    user_id: Optional[int] = None