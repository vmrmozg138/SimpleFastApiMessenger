# routers/notifications.py
from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from config.database import get_db
from config.crud import create_notification, get_notifications, mark_notification_as_read

router = APIRouter()

@router.post("/notification/")
async def send_notification(user_id: int, message: str, db: AsyncSession = Depends(get_db)):
    return await create_notification(db, user_id, message)

@router.get("/notifications/{user_id}")
async def read_notifications(user_id: int, db: AsyncSession = Depends(get_db)):
    return await get_notifications(db, user_id)

@router.post("/notification/read/")
async def mark_as_read(notification_id: int, db: AsyncSession = Depends(get_db)):
    return await mark_notification_as_read(db, notification_id)