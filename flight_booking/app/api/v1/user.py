from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select

from app.core.database import get_db
from app.api.dependency import get_current_user, require_role
from app.models.users import User
from app.schemas.user import UserRead

router = APIRouter(prefix="/users", tags=["users"])

# GET current user
@router.get("/me", response_model=UserRead)
async def read_own_profile(current_user: User = Depends(get_current_user)):
    return current_user

# GET all users
@router.get("/", response_model=list[UserRead])
async def read_users(
    current_user: User = Depends(require_role(["admin"])),
    db: AsyncSession = Depends(get_db)
):
    result = await db.execute(select(User))
    users = result.scalars().all()
    return users

# PATCH user (admin only)
@router.patch("/{user_id}", response_model=UserRead)
async def update_user(
    user_id: int,
    current_user: User = Depends(require_role(["admin"])),
    db: AsyncSession = Depends(get_db),
):
    result = await db.execute(select(User).where(User.id == user_id))
    user = result.scalars().first()

    if not user:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found")

    # Thay doi active cuar user
    user.is_active = not user.is_active
    await db.commit()
    await db.refresh(user)
    return user

# DELETE user
@router.delete("/{user_id}", status_code=204)
async def delete_user(
    user_id: int,
    current_user: User = Depends(require_role(["admin"])),
    db: AsyncSession = Depends(get_db),
):
    result = await db.execute(select(User).where(User.id == user_id))
    user = result.scalars().first()
    if not user:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found")

    await db.delete(user)
    await db.commit()
    return