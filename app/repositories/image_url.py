from app.models.image_url import ImageUrlModel
from app.repositories.base import BaseRepository


class ImageUrlRepository(BaseRepository):
    model = ImageUrlModel