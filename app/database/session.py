from app.core.config import settings
from sqlalchemy.ext.asyncio import async_sessionmaker,create_async_engine,AsyncSession

engine = create_async_engine(
    settings.database_url,
    echo=True,
    pool_size=5,
    max_overflow=5,
    pool_pre_ping=True
)

AsyncSessionLocal=async_sessionmaker(
    bind=engine,
    class_=AsyncSession,
    expire_on_commit=False
)

async def get_db():
    async with AsyncSessionLocal() as session:
        yield session
        