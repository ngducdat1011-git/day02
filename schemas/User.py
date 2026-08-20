from datetime import datetime
from pydantic import BaseModel, ConfigDict, EmailStr

class UserBase(BaseModel):
    email: EmailStr
    full_name: str
    role: str = "USER"
    is_active: bool = True

class UserCreate(BaseModel):
    email: EmailStr
    full_name: str
    password: str   

class UserUpdate(BaseModel):
    full_name: str | None = None
    role: str | None = None
    is_active: bool | None = None
    
class UserLogin(BaseModel):
    email: str
    password: str

class UserResponse(UserBase):
    id: int

    model_config = ConfigDict(from_attributes=True)