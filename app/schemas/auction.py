from pydantic import BaseModel
from typing import Optional

class AuctionBase(BaseModel):
    title: str
    description: str
    starting_price: float

class AuctionCreate(AuctionBase):
    pass

class Auction(AuctionBase):
    id: int
    user_id: int

    class Config:
        from_attributes = True
