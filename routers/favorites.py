from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from config.database import get_db
from config.crud import add_favorite_message, get_favorite_messages, delete_favorite_message

router = APIRouter()

@router.post("/favorite/")
async def create_favorite(user_id: int, message_id: int, db: AsyncSession = Depends(get_db)):
    return await add_favorite_message(db, user_id, message_id)

@router.get("/favorites/{user_id}")
async def read_favorites(user_id: int, db: AsyncSession = Depends(get_db)):
    return await get_favorite_messages(db, user_id)

@router.delete("/favorite/{favorite_id}")
async def remove_favorite(favorite_id: int, db: AsyncSession = Depends(get_db)):
    return await delete_favorite_message(db, favorite_id)