import asyncio
import asyncpg
from dotenv import load_dotenv
import os

load_dotenv(override=True)

print("USERNAME из окружения:", repr(os.getenv("USERNAME")))

async def main():
    try:
        conn = await asyncpg.connect(
            user=os.getenv("USERNAME"),
            password=os.getenv("PASSWORD"),
            host="127.0.0.1",
            port=5432,
            database="FastApiMessenger",
        )
        print("Подключение успешно!")
        await conn.close()
    except Exception as e:
        print(type(e).__name__, str(e))

asyncio.run(main())