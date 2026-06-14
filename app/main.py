from fastapi import FastAPI
from app.api.v1.endpoints.users import router as users_router
from app.api.v1.endpoints.rooms import router as rooms_router
from app.api.v1.endpoints.booking import router as booking_router

app = FastAPI()


app.include_router(users_router)
app.include_router(rooms_router)
app.include_router(booking_router)