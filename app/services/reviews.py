from app.repositories.reviews import ReviewRepository
from app.schemes.reviews import SReviewAdd, SReviewGet, SReviewUpdate
from app.services.base import BaseService


class ReviewService(BaseService):
    repository = ReviewRepository()

    async def create_review(self, review_data: SReviewAdd) -> SReviewGet:
        review = await self.repository.create(review_data.model_dump())
        return SReviewGet.model_validate(review)

    async def get_review(self, review_id: int) -> SReviewGet:
        review = await self.repository.get_by_id(review_id)
        return SReviewGet.model_validate(review)

    async def get_reviews(self) -> list[SReviewGet]:
        reviews = await self.repository.get_all()
        return [SReviewGet.model_validate(review) for review in reviews]

    async def update_review(self, review_id: int, review_data: SReviewUpdate) -> SReviewGet:
        review = await self.repository.update(review_id, review_data.model_dump(exclude_unset=True))
        return SReviewGet.model_validate(review)

    async def delete_review(self, review_id: int) -> None:
        await self.repository.delete(review_id)