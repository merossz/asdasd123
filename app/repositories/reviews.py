from app.models.reviews import Reviews
from app.repositories.base import BaseRepository
from app.schemes.reviews import SReviewGet


class ReviewRepository(BaseRepository):
    model = Reviews
    schema = SReviewGet