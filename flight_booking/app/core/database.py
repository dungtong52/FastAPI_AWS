from app.core.config import settings
from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker, AsyncSession
from typing import AsyncGenerator

engine = create_async_engine(
    settings.calculated_database_url,           # Use the calculated database URL
    echo=settings.ENV == "local",               # Log SQL queries in local environment
    pool_pre_ping=True                          # Enable pool pre-ping to check connections
)

AsyncSessionLocal = async_sessionmaker(
    bind=engine,                 # Bind the sessionmaker to the engine
    expire_on_commit=False,      # Do not expire objects on commit
)

async def get_db() -> AsyncGenerator[AsyncSession, None]:
    async with AsyncSessionLocal() as session:
        yield session