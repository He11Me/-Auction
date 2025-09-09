from pydantic import BaseModel

class BidCreate(BaseModel):
    amount: float

class Bid(BaseModel):
    id: int
    amount: float
    auction_id: int

    class Config:
        orm_mode = True
