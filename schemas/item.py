import datetime
from pydantic import BaseModel, Field


class User(BaseModel):
    id: int
    name: str
    email: str
    registration_date: datetime

class UserCreate(BaseModel):
    name: str
    email: str

class Message(BaseModel):
    sender: str
    receiver: str
    content: str
    timestamp: datetime
