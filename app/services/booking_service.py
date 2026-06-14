from datetime import datetime
from typing import List

from fastapi import HTTPException
from sqlalchemy import and_, select, delete
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.security import get_current_user
from app.models.models import Booking, Room, User


async def create_booking(
    user_id: int,
    room_id: int,
    start_time: datetime,
    end_time: datetime,
    db: AsyncSession
) -> Booking:

    if start_time >= end_time:
        raise HTTPException(
            status_code=400,
            detail="start_time должен быть меньше end_time"
        )

    room_result = await db.execute(
        select(Room).where(Room.id == room_id)
    )
    room = room_result.scalar_one_or_none()

    if room is None:
        raise HTTPException(
            status_code=404,
            detail="Комната не найдена"
        )



    new_booking = Booking(
        user_id=user_id,
        room_id=room_id,
        start_time=start_time,
        end_time=end_time,
    )

    db.add(new_booking)
    await db.commit()
    await db.refresh(new_booking)

    room_result = await db.execute(select(Room).where(Room.id == room_id))
    room = room_result.scalar_one_or_none()

    return new_booking, room


async def get_my_bookings(db: AsyncSession, current_user: User) -> List[Booking]:
    result = await db.execute(select(Booking).where(Booking.user_id == current_user.id))
    return result.scalars().all()


async def delete_my_booking(db: AsyncSession, current_user: User, booking_id: int):
    result = await db.execute(select(Booking).where(Booking.id == booking_id))
    booking = result.scalar_one_or_none()
    if booking is None:
        raise HTTPException(status_code=404,detail='Не найдено')
    if booking.user_id != current_user.id:
        raise HTTPException(status_code=403, detail='Forbidden')
    await db.delete(booking)
    await db.commit()

async def update_my_booking(db: AsyncSession,
                            current_user: User,
                            booking_id: int,
                            start_time: datetime,
                            end_time: datetime):
    result = await db.execute(select(Booking).where(Booking.id == booking_id))
    booking = result.scalar_one_or_none()
    if booking is None:
        raise HTTPException(status_code=404,detail='Не найдено')
    if booking.user_id != current_user.id:
        raise HTTPException(status_code=403, detail='Forbidden')
    if start_time >= end_time:
        raise HTTPException(status_code=400, detail='Начальное время должно быть меньше конца')
    query = select(Booking).where(
        and_(
            Booking.room_id == booking.room_id,
            Booking.id != booking.id,
            start_time < Booking.end_time,
            end_time > Booking.start_time,
        )
    )
    result = await db.execute(query)
    existing_booking = result.scalars().first()
    if existing_booking:
        raise HTTPException(status_code=409, detail='Время уже забронировано')
    booking.start_time = start_time
    booking.end_time = end_time
    await db.commit()
    await db.refresh(booking)
    return booking