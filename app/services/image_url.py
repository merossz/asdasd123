from app.repositories.image_url import ImageUrlRepository
from app.schemes.image_url import SImageUrlAdd, SImageUrlGet, SImageUrlUpdate
from app.services.base import BaseService


class ImageUrlService(BaseService):
    repository = ImageUrlRepository()

    async def create_image_url(self, image_data: SImageUrlAdd) -> SImageUrlGet:
        image = await self.repository.create(image_data.model_dump())
        return SImageUrlGet.model_validate(image)

    async def get_image_url(self, image_id: int) -> SImageUrlGet:
        image = await self.repository.get_by_id(image_id)
        return SImageUrlGet.model_validate(image)

    async def get_image_urls(self) -> list[SImageUrlGet]:
        images = await self.repository.get_all()
        return [SImageUrlGet.model_validate(image) for image in images]

    async def update_image_url(self, image_id: int, image_data: SImageUrlUpdate) -> SImageUrlGet:
        image = await self.repository.update(image_id, image_data.model_dump(exclude_unset=True))
        return SImageUrlGet.model_validate(image)

    async def delete_image_url(self, image_id: int) -> None:
        await self.repository.delete(image_id)