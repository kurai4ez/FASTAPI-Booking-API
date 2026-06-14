from fastapi import HTTPException
from app.core.security import hash_password
from app.models.models import User
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select



async def create_user(username: str, password: str, email: str, db: AsyncSession) -> User:
    user_result = await db.execute(select(User).where(User.username == username))
    if not user_result.scalar_one_or_none():
        user = User(username=username, hashed_password=hash_password(password), email=email)
        db.add(user)
        await db.commit()
        await db.refresh(user)
        return user
    else:
        raise HTTPException(status_code=409, detail="Пользователь есть")

async def get_users(db: AsyncSession) -> User:
    result = await db.execute(select(User))
    users = result.scalars().all()
    return users

