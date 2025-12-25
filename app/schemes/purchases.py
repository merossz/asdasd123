from pydantic import BaseModel
from typing import Optional


class SPurchaseAdd(BaseModel):
    name: str
    amount: float
    role_id: int


class SPurchaseGet(SPurchaseAdd):
    id: int


class SPurchaseUpdate(BaseModel):
    name: Optional[str] = None
    amount: Optional[float] = None
    role_id: Optional[int] = None