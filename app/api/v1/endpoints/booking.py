from typing import List
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from starlette import status

from app.core.security import get_current_user
from app.models import User, Booking
from app.schemas.booking import BookingCreate, BookingResponse, MessageResponse, BookingUpdate
from app.db.database import get_db
from app.services.booking_service import create_booking, get_my_bookings, delete_my_booking, update_my_booking
from app.tasks import send_booking_email

router = APIRouter(prefix='/bookings', tags=['Bookings'])

@router.post('/', response_model=BookingResponse,status_code=status.HTTP_201_CREATED)
async def booking_create(
        booking: BookingCreate,
        db: AsyncSession = Depends(get_db),
        current_user: User = Depends(get_current_user)):
    new_booking,room  = await create_booking(user_id=current_user.id,
                                room_id=booking.room_id,
                                start_time=booking.start_time,
                                end_time=booking.end_time,
                                db=db)
    send_booking_email.delay(
        to_email=current_user.email,
        username=current_user.username,
        room_name=f'{room.name}'

    )
    return new_booking




@router.get('/my', response_model=List[BookingResponse])
async def my_bookings(db: AsyncSession = Depends(get_db),
                      current_user: User = Depends(get_current_user)
                      ) -> List[BookingResponse]:
    return await get_my_bookings(db=db, current_user=current_user)


@router.delete('/{booking_id}',response_model=MessageResponse)
async def delete_booking(
    id: int,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    await delete_my_booking(
        db=db,
        current_user=current_user,
        booking_id=id
    )
    return MessageResponse(message='Booking deleted')

@router.patch('/{booking_id}', response_model=BookingResponse)
async def update_booking(booking:BookingUpdate,
                         booking_id: int,
                         db: AsyncSession = Depends(get_db),
                         current_user: User = Depends(get_current_user)):
    return await update_my_booking(
        db=db,
        current_user=current_user,
        booking_id=booking_id,
        start_time=booking.start_time,
        end_time=booking.end_time,
    )