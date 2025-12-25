from pydantic import BaseModel
from typing import Optional


class SImageUrlAdd(BaseModel):
    url: str


class SImageUrlGet(SImageUrlAdd):
    id: int


class SImageUrlUpdate(BaseModel):
    url: Optional[str] = None