
from contextlib import asynccontextmanager

from fastapi import FastAPI, HTTPException, Request
from fastapi.responses import JSONResponse

from config.database import create_tables, close_db

# Импорт моделей для регистрации в Base.metadata
import models.user
import models.contact
import models.group
import models.message
import models.notification

# Импорт роутеров
from routers import (
    users,
    messages,
    status,
    profile,
    groups,
    favorites,
    notifications,
)


@asynccontextmanager
async def lifespan(app: FastAPI):
    await create_tables()
    yield
    await close_db()


app = FastAPI(lifespan=lifespan)


# Подключение роутеров
app.include_router(users.router)
app.include_router(messages.router)
app.include_router(status.router)
app.include_router(profile.router)
app.include_router(groups.router)
app.include_router(favorites.router)
app.include_router(notifications.router)


@app.get("/")
async def root():
    return {"message": "Приложение работает"}


@app.exception_handler(HTTPException)
async def http_exception_handler(request: Request, exc: HTTPException):
    return JSONResponse(
        status_code=exc.status_code,
        content={"message": exc.detail},
    )


if __name__ == "__main__":
    import uvicorn

    uvicorn.run(app, host="127.0.0.1", port=8000, log_level="info")
