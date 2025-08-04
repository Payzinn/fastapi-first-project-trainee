from sqlalchemy import Column, Integer, String, JSON, ForeignKey, DateTime, DATETIME, Computed, func, DDL, Date
from app.database import Base
from sqlalchemy.sql.expression import text

class Bookings(Base):
    __tablename__ = "bookings"
    id = Column(Integer, primary_key=True)
    room_id = Column(ForeignKey("rooms.id"))
    user_id = Column(ForeignKey("users.id"))
    date_from = Column(Date, nullable=False)
    date_to = Column(Date, nullable=False)
    price = Column(Integer, nullable=False) 
    total_days = Column(Integer, Computed(text("(date_to - date_from)")), nullable=False)
    total_cost = Column(Integer, Computed(text("(price * (date_to - date_from))")), nullable=False)