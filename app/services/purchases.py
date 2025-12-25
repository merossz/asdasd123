from app.repositories.purchases import PurchaseRepository
from app.schemes.purchases import SPurchaseAdd, SPurchaseGet, SPurchaseUpdate
from app.services.base import BaseService


class PurchaseService(BaseService):
    repository = PurchaseRepository()

    async def create_purchase(self, purchase_data: SPurchaseAdd) -> SPurchaseGet:
        purchase = await self.repository.create(purchase_data.model_dump())
        return SPurchaseGet.model_validate(purchase)

    async def get_purchase(self, purchase_id: int) -> SPurchaseGet:
        purchase = await self.repository.get_by_id(purchase_id)
        return SPurchaseGet.model_validate(purchase)

    async def get_purchases(self) -> list[SPurchaseGet]:
        purchases = await self.repository.get_all()
        return [SPurchaseGet.model_validate(purchase) for purchase in purchases]

    async def update_purchase(self, purchase_id: int, purchase_data: SPurchaseUpdate) -> SPurchaseGet:
        purchase = await self.repository.update(purchase_id, purchase_data.model_dump(exclude_unset=True))
        return SPurchaseGet.model_validate(purchase)

    async def delete_purchase(self, purchase_id: int) -> None:
        await self.repository.delete(purchase_id)