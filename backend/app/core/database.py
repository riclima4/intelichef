"""
Database engine and session configuration.
"""

# TODO: Set up async SQLAlchemy engine and session factory
# from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker
# from app.core.config import settings
#
# engine = create_async_engine(settings.database_url, echo=settings.debug)
# async_session = async_sessionmaker(engine, expire_on_commit=False)
#
# async def get_db():
#     async with async_session() as session:
#         yield session
