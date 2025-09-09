from sqlalchemy import Column, Integer, String, ForeignKey
from app.db.database import Base

class Review(Base):
    __tablename__ = "reviews"
    id = Column(Integer, primary_key=True, index=True)
    content = Column(String)
    rating = Column(Integer)
    auction_id = Column(Integer, ForeignKey("auctions.id"))

    def __repr__(self):
        return f"<Review(id={self.id}, auction_id={self.auction_id}, rating={self.rating})>"
