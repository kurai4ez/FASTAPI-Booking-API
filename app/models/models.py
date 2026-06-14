from sqlalchemy import Column, Integer, String, DateTime, ForeignKey, func
from sqlalchemy.orm import DeclarativeBase, relationship


class Base(DeclarativeBase):
    pass

class User(Base):
    __tablename__ = 'users'

    id = Column(Integer, primary_key=True)
    username = Column(String, unique=True,nullable=False)
    hashed_password = Column(String,nullable=False)
    email = Column(String, unique=True,nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now(), nullable=False)
    bookings = relationship("Booking", back_populates="user")


class Room(Base):
    __tablename__ = 'rooms'

    id = Column(Integer, primary_key=True)
    name = Column(String,nullable=False)
    bookings = relationship("Booking", back_populates="room")


class Booking(Base):
    __tablename__ = 'bookings'

    id = Column(Integer, primary_key=True)
    user_id = Column(Integer, ForeignKey('users.id'), nullable=False)
    room_id = Column(Integer, ForeignKey('rooms.id'), nullable=False)
    start_time = Column(DateTime(timezone=True), nullable=False)
    end_time = Column(DateTime(timezone=True), nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now(), nullable=False)
    room = relationship("Room", back_populates="bookings")
    user = relationship("User", back_populates="bookings")

