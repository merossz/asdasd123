from fastapi import APIRouter

from app.api.dependencies import DBDep
from app.schemes.purchases import SPurchaseAdd, SPurchaseGet, SPurchaseUpdate
from app.services.purchases import PurchaseService

router = APIRouter(prefix="/purchases", tags=["Управление покупками"])


@router.post("/", summary="Создание новой покупки")
async def create_purchase(
    purchase_data: SPurchaseAdd,
    db: DBDep,
) -> SPurchaseGet:
    return await PurchaseService(db).create_purchase(purchase_data)


@router.get("/", summary="Получение списка покупок")
async def get_all_purchases(
    db: DBDep,
) -> list[SPurchaseGet]:
    return await PurchaseService(db).get_purchases()


@router.get("/{id}", summary="Получение конкретной покупки")
async def get_purchase(
    db: DBDep,
    id: int,
) -> SPurchaseGet:
    return await PurchaseService(db).get_purchase(id)


@router.put("/{id}", summary="Изменение конкретной покупки")
async def update_purchase(
    db: DBDep,
    purchase_data: SPurchaseUpdate,
    id: int,
) -> SPurchaseGet:
    return await PurchaseService(db).update_purchase(id, purchase_data)


@router.delete("/{id}", summary="Удаление конкретной покупки")
async def delete_purchase(
    db: DBDep,
    id: int,
) -> dict[str, str]:
    await PurchaseService(db).delete_purchase(id)
    return {"status": "OK"}