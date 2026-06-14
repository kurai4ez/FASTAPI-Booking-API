from datetime import datetime
from typing import List
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from starlette import status

from app.models import Room
from app.schemas.rooms import RoomResponse, RoomCreate
from app.db.database import get_db
from app.services.room_service import create_room, get_rooms, search_rooms

router = APIRouter(prefix="/rooms", tags=["Rooms"])

@router.post('/', response_model=RoomResponse,status_code=status.HTTP_201_CREATED)
async def create_rooms(room: RoomCreate, db: AsyncSession = Depends(get_db)):
    return await create_room(name=room.name, db=db)

@router.get('/', response_model=List[RoomResponse])
async def read_rooms(db: AsyncSession = Depends(get_db)):
    return await get_rooms(db=db)

@router.get('/available', response_model=RoomResponse)
async def search_rooms_endpoint(start_time: datetime, end_time: datetime, db: AsyncSession = Depends(get_db),):
    return await search_rooms(
        db=db,
        start_time=start_time,
        end_time=end_time,
    )