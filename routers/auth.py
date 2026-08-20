from fastapi import APIRouter, Depends, HTTPException
from fastapi.security import OAuth2PasswordBearer
from sqlalchemy.orm import Session
from jose import jwt, JWTError

from schemas.User import UserResponse, UserCreate, UserLogin
from db.database import get_db
from models import User
from core.security import (
    hash_password,
    verify_password,
    SECRET_KEY,
    JWT_ALGORITHM
)

router = APIRouter(
    prefix="/auth",
    tags=["Authentication"]
)

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/auth/login")

@router.post("/register", response_model=UserResponse)
def register(user: UserCreate, db: Session = Depends(get_db)):
    existing_user = db.query(User).filter(User.email == user.email).first()
    
    if existing_user:
        raise HTTPException(
            status_code=400,
            detail= "Email đã tồn tại"
        )
        
    new_user = User(
        email = user.email,
        full_name = user.full_name,
        password_hash = hash_password(user.password),
        role = "USER",
        is_active = True
    )   
    
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    
    return new_user

@router.post("/login")
def login(user: UserLogin, db: Session = Depends(get_db)):
    existing_user = db.query(User).filter(User.email == user.email).first()

    if not existing_user:
        raise HTTPException(
            status_code=401,
            detail="Email hoặc password không đúng"
        )

    if not verify_password(user.password, existing_user.password_hash):
        raise HTTPException(
            status_code=401,
            detail="Email hoặc password không đúng"
        )

    access_token = jwt.encode(
        {"user_id": existing_user.id},
        SECRET_KEY,
        algorithm=JWT_ALGORITHM
    )

    return {
        "access_token": access_token,
        "token_type": "bearer"
    }


def get_current_user(
    token: str = Depends(oauth2_scheme),
    db: Session = Depends(get_db)
):
    try:
        payload = jwt.decode(
            token,
            SECRET_KEY,
            algorithms=[JWT_ALGORITHM]
        )

        user_id = payload.get("user_id")

        if user_id is None:
            raise HTTPException(
                status_code=401,
                detail="Token không hợp lệ"
            )

    except JWTError:
        raise HTTPException(
            status_code=401,
            detail="Token không hợp lệ"
        )

    user = db.query(User).filter(User.id == user_id).first()

    if user is None:
        raise HTTPException(
            status_code=401,
            detail="User không tồn tại"
        )

    return user

def admin_required(current_user: User = Depends(get_current_user)):
    if current_user.role != "ADMIN":
        raise HTTPException(
            status_code=403,
            detail="Không có quyền truy cập"
        )

    return current_user


@router.get("/me")
def get_me(current_user: User = Depends(get_current_user)):
    return current_user

@router.get("/admin")
def admin_test(current_user: User = Depends(admin_required)):
    return {
        "message": "Bạn là ADMIN"
    }
