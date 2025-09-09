from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from app.schemas.review import ReviewCreate, Review
from app.crud.review import create_review, get_reviews_for_auction
from app.db.database import SessionLocal

router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/reviews/", response_model=Review)
def create_new_review(review: ReviewCreate, db: Session = Depends(get_db), auction_id: int = 1):
    return create_review(db=db, review=review, auction_id=auction_id)

@router.get("/auctions/{auction_id}/reviews", response_model=List[Review])
def get_reviews_for_auction(auction_id: int, db: Session = Depends(get_db)):
    return get_reviews_for_auction(db=db, auction_id=auction_id)
