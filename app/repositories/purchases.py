from app.models.purchases import PurchaseModel
from app.repositories.base import BaseRepository


class PurchaseRepository(BaseRepository):
    model = PurchaseModel