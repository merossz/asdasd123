from fastapi import APIRouter

from app.api.dependencies import DBDep
from app.schemes.reviews import SReviewAdd, SReviewGet, SReviewUpdate
from app.services.reviews import ReviewService

router = APIRouter(prefix="/reviews", tags=["Управление отзывами"])


@router.post("/", summary="Создание нового отзыва")
async def create_review(
    review_data: SReviewAdd,
    db: DBDep,
) -> SReviewGet:
    return await ReviewService(db).create_review(review_data)


@router.get("/", summary="Получение списка отзывов")
async def get_all_reviews(
    db: DBDep,
) -> list[SReviewGet]:
    return await ReviewService(db).get_reviews()


@router.get("/{id}", summary="Получение конкретного отзыва")
async def get_review(
    db: DBDep,
    id: int,
) -> SReviewGet:
    return await ReviewService(db).get_review(id)


@router.put("/{id}", summary="Изменение конкретного отзыва")
async def update_review(
    db: DBDep,
    review_data: SReviewUpdate,
    id: int,
) -> SReviewGet:
    return await ReviewService(db).update_review(id, review_data)


@router.delete("/{id}", summary="Удаление конкретного отзыва")
async def delete_review(
    db: DBDep,
    id: int,
) -> dict[str, str]:
    await ReviewService(db).delete_review(id)
    return {"status": "OK"}