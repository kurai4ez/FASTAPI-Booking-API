from datetime import datetime
from pydantic import BaseModel, ConfigDict


class BookingCreate(BaseModel):
    room_id: int
    start_time: datetime
    end_time: datetime

class BookingResponse(BaseModel):
    id: int
    room_id: int
    start_time: datetime
    end_time: datetime
    model_config = ConfigDict(from_attributes=True)
    created_at: datetime

class MessageResponse(BaseModel):
    message: str

class BookingUpdate(BaseModel):
    start_time: datetime
    end_time: datetime