from sqlalchemy import text
from sqlalchemy.ext.asyncio import AsyncEngine
from sqlmodel import create_engine

from src.config import Config

# db engine
engine = AsyncEngine(create_engine(url=Config.DATABASE_URL, echo=True))


async def init_db():
    async with engine.begin() as conn:
        statement = text("select 'abc';")
        result = await conn.execute(statement)
        print(result.all())
