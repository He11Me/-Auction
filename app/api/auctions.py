from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from app.schemas.auction import AuctionCreate, Auction
from app.crud.auction import create_auction, get_auction_by_id, get_auctions
from app.db.database import SessionLocal
from app.models.auction import Auction

router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

def get_all_auctions(db: Session):
    return db.query(Auction).all()

@router.post("/auctions/", response_model=Auction)
def create_new_auction(auction: AuctionCreate, db: Session = Depends(get_db), user_id: int = 1):
    db_auction = create_auction(db=db, auction=auction, user_id=user_id)
    return db_auction  # Возвращаем SQLAlchemy объект, он будет преобразован в Pydantic модель

#@router.post("/auctions/", response_model=Auction)
#def create_new_auction(auction: AuctionCreate, db: Session = Depends(get_db), user_id: int = 1):
#    # Логика создания нового аукциона
#    return create_auction(db=db, auction=auction, user_id=user_id)

@router.get("/auctions/", response_model=List[Auction])
def get_auctions_list(skip: int = 0, limit: int = 10, db: Session = Depends(get_db)):
    return get_auctions(db=db, skip=skip, limit=limit)

@router.get("/auctions/{auction_id}", response_model=Auction)
def get_auction(auction_id: int, db: Session = Depends(get_db)):
    db_auction = get_auction_by_id(db, auction_id)
    if db_auction is None:
        raise HTTPException(status_code=404, detail="Auction not found")
    return db_auction
