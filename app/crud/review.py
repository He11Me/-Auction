from sqlalchemy.orm import Session
from app.models.review import Review
from app.schemas.review import ReviewCreate

def create_review(db: Session, review: ReviewCreate, auction_id: int):
    db_review = Review(**review.dict(), auction_id=auction_id)
    db.add(db_review)
    db.commit()
    db.refresh(db_review)
    return db_review

def get_reviews_for_auction(db: Session, auction_id: int):
    return db.query(Review).filter(Review.auction_id == auction_id).all()
