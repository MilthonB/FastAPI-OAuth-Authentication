
from sqlalchemy.ext.asyncio import AsyncSession, create_async_engine

from sqlalchemy.orm import sessionmaker

from app.core.envs.config import DATABASE_URL

engine = create_async_engine(
    DATABASE_URL,
    echo=True, # Enable SQL query logging for debugging only development purposes
    # future=True,
)

AsyncSessionLocal = sessionmaker(
    bind=engine, # Bind the engine
    class_=AsyncSession, # Use AsyncSession for asynchronous operations
    expire_on_commit=False, # Prevents attributes from being expired after commit
)

async def get_db_connection() -> AsyncSession:
    """
    Dependency that provides a database session for each request.
    Ensures proper opening and closing of the session.
    """
    async with AsyncSessionLocal() as session:
        try:
            yield session
        finally:
            await session.close()
