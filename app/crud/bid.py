from sqlalchemy.orm import Session
from app.models.bid import Bid
from app.schemas.bid import BidCreate

def create_bid(db: Session, bid: BidCreate, user_id: int, auction_id: int):
    db_bid = Bid(**bid.dict(), user_id=user_id, auction_id=auction_id)
    db.add(db_bid)
    db.commit()
    db.refresh(db_bid)
    return db_bid

def get_bids_for_auction(db: Session, auction_id: int):
    return db.query(Bid).filter(Bid.auction_id == auction_id).all()
