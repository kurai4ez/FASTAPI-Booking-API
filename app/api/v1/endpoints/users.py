from typing import List

import jwt
from fastapi.security import OAuth2PasswordRequestForm
from fastapi import APIRouter, Depends, HTTPException, Response, Request
from sqlalchemy.ext.asyncio import AsyncSession
from starlette import status

from app.models import User
from app.schemas.user import UserCreate, UserResponse, LoginResponse,LoginRequest
from app.db.database import get_db
from app.services.user_service import create_user, get_users
from app.core.security import authenticate_user, create_access_token, get_current_user, create_refresh_token, get_refresh_token

router = APIRouter(prefix="/users", tags=["Users"])

@router.post('/', response_model=UserResponse,status_code=status.HTTP_201_CREATED)
async def create_user_endpoint(
        user: UserCreate,
        db: AsyncSession = Depends(get_db)
):
    return await create_user(db=db,
                             username=user.username,
                             password=user.password,
                             email=user.email)

@router.get('/', response_model=List[UserResponse])
async def read_users(db: AsyncSession = Depends(get_db)):
    return await get_users(db=db)

@router.post('/login', response_model=LoginResponse)
async def login_endpoint(
    response: Response,
    form_data: OAuth2PasswordRequestForm = Depends(),
    db: AsyncSession = Depends(get_db)
):
    user = await authenticate_user(
        username=form_data.username,
        password=form_data.password,
        db=db
    )

    if user is None:
        raise HTTPException(
            status_code=401,
            detail="Неправильный логин или пароль"
        )

    token_response = create_access_token(
        {"sub": str(user.id), "type": "access"}
    )
    refresh_token = create_refresh_token(
        {"sub": str(user.id), "type": "refresh"}
    )

    response.set_cookie(
        key='refresh_token',
        value=refresh_token,
        httponly=True,
        samesite='lax',
        max_age=7*24*3600

    )

    return {
        "access_token": token_response,
        "token_type": "bearer"
    }

@router.get('/me', response_model=UserResponse)
async def read_me(current_user: User = Depends(get_current_user)):
    return current_user

@router.post('/refresh')
async def refresh_user_endpoint(
        tokens: dict = Depends(get_refresh_token)
):
    return tokens
