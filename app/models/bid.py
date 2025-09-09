from sqlalchemy import Column, Integer, Float, ForeignKey
from sqlalchemy.orm import relationship
from app.db.database import Base

class Bid(Base):
    __tablename__ = "bids"
    id = Column(Integer, primary_key=True, index=True)
    amount = Column(Float)
    auction_id = Column(Integer, ForeignKey("auctions.id"))
    user_id = Column(Integer, ForeignKey("users.id"))

    auction = relationship("Auction", back_populates="bids")
    user = relationship("User")

    def __repr__(self):
        return f"<Bid(id={self.id}, amount={self.amount}, auction_id={self.auction_id})>"
