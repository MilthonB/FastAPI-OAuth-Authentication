

from app.core.database.db_core import engine
from app.models.user_model import Base


async def init_db():    
    """
    Initialize the database by creating all tables.
    This function should be called at application startup.
    """
    async with engine.begin() as conn:
        # Uncomment the next line if you want to drop all existing tables
        # await conn.run_sync(Base.metadata.drop_all)
        await conn.run_sync(Base.metadata.create_all)
    print("Database initialized with all tables created.")

