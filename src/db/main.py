from sqlalchemy.ext.asyncio import AsyncEngine
from sqlmodel import SQLModel, create_engine

from src.config import Config
from src.Healthcare.models import Patient

# db engine
engine = AsyncEngine(create_engine(url=Config.DATABASE_URL, echo=True))


async def init_db():
    async with engine.begin() as conn:
        from src.Healthcare.models import Patient

        await conn.run_sync(SQLModel.metadata.create_all)
