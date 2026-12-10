from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from config.database import get_db
from config.crud import create_private_message, get_private_messages, mark_message_as_read

router = APIRouter()


@router.post("/private_message/")
async def send_private_message(sender_id: int, receiver_id: int, content: str, db: AsyncSession = Depends(get_db)):
    return await create_private_message(db, sender_id, receiver_id, content)

@router.get("/private_message/")
async def read_private_messages(user_id: int, db: AsyncSession = Depends(get_db)):
    return await get_private_messages(db, user_id)

@router.post("/private_message/read/")
async def mark_as_read(message_id: int, db: AsyncSession = Depends(get_db)):
    return await mark_message_as_read(db, message_id)