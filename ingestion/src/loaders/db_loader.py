import logging
from typing import Dict, Any

logger = logging.getLogger(__name__)

class DBLoader:
    """Loader for saving processed data into the main database."""

    def __init__(self, db_url: str):
        self.db_url = db_url

    async def load(self, data: Dict[str, Any]) -> bool:
        """Load data into the database."""
        from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker, AsyncSession
        from sqlalchemy import text
        
        logger.info(f"Loading recipe into DB: {data.get('title', 'Unknown')}")
        
        try:
            engine = create_async_engine(self.db_url)
            async_session = async_sessionmaker(engine, expire_on_commit=False, class_=AsyncSession)
            
            async with async_session() as session:
                async with session.begin():
                    # Simplified insertion logic for the ingestion pipeline
                    # In a real scenario, we'd use the Recipe model
                    query = text("""
                        INSERT INTO recipes (title, description, instructions, cooking_time, servings)
                        VALUES (:title, :description, :instructions, :cooking_time, :servings)
                        ON CONFLICT (title) DO NOTHING
                    """)
                    await session.execute(query, {
                        "title": data.get("title"),
                        "description": data.get("description", ""),
                        "instructions": data.get("instructions", ""),
                        "cooking_time": data.get("cooking_time"),
                        "servings": data.get("servings")
                    })
            return True
        except Exception as e:
            logger.error(f"Failed to load recipe into DB: {str(e)}")
            return False
