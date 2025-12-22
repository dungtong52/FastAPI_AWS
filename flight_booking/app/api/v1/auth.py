from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select

from app.schemas.user import UserCreate, UserRead, UserLogin
from app.schemas.token import Token
from app.core.security import hash_password, verify_password, create_access_token
from app.core.database import get_db
from app.models.users import User

router = APIRouter(prefix="/auth", tags=["auth"])

@router.post("/register", response_model=UserRead)
async def register(user_in: UserCreate, db: AsyncSession = Depends(get_db)):
    # Kiem tra email da ton tai
    result = await db.execute(select(User).where(User.email == user_in.email))
    user = result.scalars().first()
    if user:
        raise HTTPException(status_code=400, detail="Email da ton tai")

    # Hash password
    hashed_password = hash_password(user_in.password)

    new_user = User(
        name = user_in.name,
        email = user_in.email,
        password_hash = hashed_password
    )

    db.add(new_user)
    await db.commit()
    await db.refresh(new_user)
    return new_user

@router.post("/login", response_model=Token)
async def login(user_in: UserLogin, db: AsyncSession = Depends(get_db)):
    result = await db.execute(select(User).where(User.email == user_in.email))
    user = result.scalars().first()
    if not user:
        raise HTTPException(status_code=401, detail="Thông tin đăng nhập không hợp lệ")

    if not verify_password(user_in.password, user.password_hash):
        raise HTTPException(status_code=401, detail="Thông tin đăng nhập không hợp lệ")
    
    if not user.is_active:
        raise HTTPException(status_code=403, detail="User bị khóa")
    
    access_token = create_access_token(subject=str(user.id))
    return Token(access_token=access_token)