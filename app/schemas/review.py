from pydantic import BaseModel

class ReviewCreate(BaseModel):
    content: str
    rating: int

class Review(BaseModel):
    id: int
    content: str
    rating: int
    auction_id: int

    class Config:
        orm_mode = True
