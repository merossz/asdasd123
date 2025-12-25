from fastapi import APIRouter

from app.api.dependencies import DBDep
from app.schemes.image_url import SImageUrlAdd, SImageUrlGet, SImageUrlUpdate
from app.services.image_url import ImageUrlService

router = APIRouter(prefix="/images", tags=["Управление изображениями"])


@router.post("/", summary="Создание нового изображения")
async def create_image(
    image_data: SImageUrlAdd,
    db: DBDep,
) -> SImageUrlGet:
    return await ImageUrlService(db).create_image_url(image_data)


@router.get("/", summary="Получение списка изображений")
async def get_all_images(
    db: DBDep,
) -> list[SImageUrlGet]:
    return await ImageUrlService(db).get_image_urls()


@router.get("/{id}", summary="Получение конкретного изображения")
async def get_image(
    db: DBDep,
    id: int,
) -> SImageUrlGet:
    return await ImageUrlService(db).get_image_url(id)


@router.put("/{id}", summary="Изменение конкретного изображения")
async def update_image(
    db: DBDep,
    image_data: SImageUrlUpdate,
    id: int,
) -> SImageUrlGet:
    return await ImageUrlService(db).update_image_url(id, image_data)


@router.delete("/{id}", summary="Удаление конкретного изображения")
async def delete_image(
    db: DBDep,
    id: int,
) -> dict[str, str]:
    await ImageUrlService(db).delete_image_url(id)
    return {"status": "OK"}