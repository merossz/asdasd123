from app.models.reviews import Reviews
from app.repositories.base import BaseRepository


class ReviewRepository(BaseRepository):
    model = Reviews