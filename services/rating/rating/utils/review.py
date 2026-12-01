from collections.abc import Iterable

from rating.models import UserReview, UserReviewData, UserReviewOutput


def extract_review(review: UserReview) -> UserReviewData:
    user_review = UserReviewOutput(
        id=review.id,
        user_id=review.user_id,
        product_id=review.product_id,
        title=review.title,
        author=review.author,
        review=review.review,
        rating=review.rating,
        date_reviewed=review.date_reviewed,
        date_purchased=review.date_purchased,
    )
    user_review_dict = user_review.to_dict()
    return user_review_dict


def extract_reviews(reviews: Iterable[UserReview]) -> list[UserReviewData]:
    return [extract_review(review) for review in reviews]
