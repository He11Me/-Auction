from sqlalchemy.orm import Session
from app.models.auction import Auction as AuctionModel
from app.schemas.auction import AuctionCreate

def create_auction(db: Session, auction: AuctionCreate, user_id: int):
    db_auction = AuctionModel(**auction.dict(), user_id=user_id)
    db.add(db_auction)
    db.commit()
    db.refresh(db_auction)
    return db_auction

def get_auction_by_id(db: Session, auction_id: int):
    return db.query(AuctionModel).filter(AuctionModel.id == auction_id).first()

def get_auctions(db: Session, skip: int = 0, limit: int = 10):
    return db.query(AuctionModel).offset(skip).limit(limit).all()
