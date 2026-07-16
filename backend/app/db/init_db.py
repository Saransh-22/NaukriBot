from app.db.database import Base, engine
from app.models import *
from app.core.config import settings

async def init_db():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)