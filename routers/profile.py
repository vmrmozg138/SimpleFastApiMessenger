from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from config.database import get_db
from config.crud import get_user, update_user_profile
from config.auth import get_current_user
from models.user import User
from pydantic import BaseModel, ConfigDict

class ProfileResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    name: str
    email: str
    status: str


router = APIRouter()


@router.get("/profile/{user_id}", response_model=ProfileResponse)
async def read_profile(
    user_id: int,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    if current_user.id != user_id:
        raise HTTPException(
            status_code=403,
            detail="Нет доступа к чужому профилю"
        )
    return await get_user(db, user_id)


@router.put("/profile/{user_id}", response_model=ProfileResponse)
async def update_profile(
    user_id: int,
    name: str,
    email: str,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    if current_user.id != user_id:
        raise HTTPException(
            status_code=403,
            detail="Нет доступа к чужому профилю"
        )
    return await update_user_profile(db, user_id, name, email)