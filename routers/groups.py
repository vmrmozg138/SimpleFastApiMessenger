from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from config.database import get_db
from config.crud import create_group, add_user_to_group, create_group_message, get_group_messages

router = APIRouter()

@router.post("/group/")
async def create_new_group(name: str, db: AsyncSession = Depends(get_db)):
    return await create_group(db, name)

@router.post("/group/{group_id}/user/")
async def add_user(group_id: int, user_id: int, db: AsyncSession = Depends(get_db)):
    return await add_user_to_group(db, group_id, user_id)

@router.post("/group/{group_id}/message/")
async def send_group_message(group_id: int, sender_id: int, content: str, db: AsyncSession = Depends(get_db)):
    return await create_group_message(db, group_id, sender_id, content)

@router.get("/group/{group_id}/messages/")
async def read_group_messages(group_id: int, db: AsyncSession = Depends(get_db)):
    return await get_group_messages(db, group_id)