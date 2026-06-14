from pydantic import BaseModel, Field, ConfigDict, EmailStr
from typing import Annotated



class UserCreate(BaseModel):
    username: Annotated[str, Field(min_length=4, max_length=25)]
    password: Annotated[str, Field(min_length=8, max_length=40)]
    email: EmailStr

class UserResponse(BaseModel):
    id: int
    username: str
    email: EmailStr | None=None
    model_config = ConfigDict(from_attributes=True)

class LoginRequest(BaseModel):
    username: str
    password: str

class LoginResponse(BaseModel):
    access_token: str
    token_type: str