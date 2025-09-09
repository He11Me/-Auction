from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from app.schemas.bid import BidCreate, Bid
from app.crud.bid import create_bid, get_bids_for_auction
from app.db.database import SessionLocal

router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/bids/", response_model=Bid)
def place_bid(bid: BidCreate, db: Session = Depends(get_db), auction_id: int = 1, user_id: int = 1):
    return create_bid(db=db, bid=bid, user_id=user_id, auction_id=auction_id)

@router.get("/auctions/{auction_id}/bids", response_model=List[Bid])
def get_bids_for_auction(auction_id: int, db: Session = Depends(get_db)):
    return get_bids_for_auction(db=db, auction_id=auction_id)
