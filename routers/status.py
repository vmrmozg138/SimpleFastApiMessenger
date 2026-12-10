from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession

from config.database import get_db
from config.crud import set_user_status, get_user_status


router = APIRouter()


@router.post("/status/")
async def update_status(
    user_id: int,
    status: str,
    db: AsyncSession = Depends(get_db)
):
    return await set_user_status(db, user_id, status)


@router.get("/status/{user_id}")
async def read_status(
    user_id: int,
    db: AsyncSession = Depends(get_db)
):
    return await get_user_status(db, user_id)
