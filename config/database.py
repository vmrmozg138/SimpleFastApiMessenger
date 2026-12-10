import os
from dotenv import load_dotenv
from sqlalchemy.ext.asyncio import (
    create_async_engine,
    AsyncSession,
    async_sessionmaker,
)
from sqlalchemy.orm import declarative_base
from sqlalchemy.engine import URL

load_dotenv(override=True)
USERNAME = os.getenv("USERNAME")
PASSWORD = os.getenv("PASSWORD")


DATABASE_URL = URL.create(
    drivername="postgresql+asyncpg",
    username=USERNAME,
    password=PASSWORD,
    host="127.0.0.1",
    port=5432,
    database="FastApiMessenger",
)

# Асинхронный движок PostgreSQL
engine = create_async_engine(
    DATABASE_URL,
    echo=True,
)

# Единый базовый класс всех моделей
Base = declarative_base()

# Фабрика асинхронных сессий
AsyncSessionLocal = async_sessionmaker(
    bind=engine,
    class_=AsyncSession,
    expire_on_commit=False,
)

# Получение асинхронной сессии
async def get_db():
    async with AsyncSessionLocal() as session:
        yield session

# Создание таблиц
async def create_tables():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

# Закрытие подключения
async def close_db():
    await engine.dispose()
