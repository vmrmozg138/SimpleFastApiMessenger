from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from config.database import get_db
from config.crud import create_private_message, get_private_messages, mark_message_as_read
from config.auth import get_current_user
from models.user import User

router = APIRouter()


@router.post("/private_message/")
async def send_private_message(
        receiver_id: int,
        content: str,
        db: AsyncSession = Depends(get_db),
        current_user: User = Depends(get_current_user)):
    return await create_private_message(db, current_user.id, receiver_id, content)

@router.get("/private_message/")
async def read_private_messages(
        current_user: User = Depends(get_current_user),
        db: AsyncSession = Depends(get_db)):
    messages = await get_private_messages(db, current_user.id)
    print("CURRENT USER ID:", current_user.id)
    print("FOUND MESSAGES:", messages)
    return messages

@router.post("/private_message/read/")
async def mark_as_read(
        message_id: int,
        db: AsyncSession = Depends(get_db),
        current_user: User = Depends(get_current_user)):
    message = await mark_message_as_read(db, message_id, current_user.id)
    if message is None:
        raise HTTPException(
            status_code=404,
            detail="Сообщение не найдено"
        )
    return message