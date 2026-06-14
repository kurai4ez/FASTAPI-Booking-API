from datetime import datetime
from typing import List

from fastapi import HTTPException

from app.models import Booking
from app.models.models import Room
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select

async def create_room(name: str, db: AsyncSession) -> Room:
    room_result = await db.execute(select(Room).where(Room.name == name))
    if not room_result.scalar_one_or_none():
        room = Room(name=name)
        db.add(room)
        await db.commit()
        await db.refresh(room)
        return room
    else:
        raise HTTPException(status_code=409, detail="Комната уже существует")

async def get_rooms(db: AsyncSession) -> List[Room]:
    result = await db.execute(select(Room))
    rooms = result.scalars().all()
    return rooms

async def search_rooms(db: AsyncSession, start_time: datetime, end_time: datetime) -> List[Room]:
    if start_time >= end_time:
        raise HTTPException(
            status_code=400,
            detail="Начальное время должно быть меньше конечного"
        )
    busy_result = await db.execute(
        select(Booking).where(
            start_time < Booking.end_time,
            end_time > Booking.start_time,
        )
    )
    busy_bookings = busy_result.scalars().all()
    busy_rooms_id = [booking.room_id for booking in busy_bookings]
    free_rooms = await db.execute(Room).where(Room.id.notin_(busy_rooms_id))
    free_rooms = free_rooms.scalars().all()
    return free_rooms


# по указанному пересечению времени - проверить наличие букинга, если он отсутствует - выдать список всех свободных комнат в данном отрезке