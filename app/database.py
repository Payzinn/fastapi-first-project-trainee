# стандартный импорт для работы с БД
from sqlalchemy.ext.asyncio import AsyncSession, create_async_engine
from sqlalchemy.orm import DeclarativeBase, sessionmaker
from .config import settings

# alembic init migrations - применение миграций команда
DATABASE_URL = f"postgresql+asyncpg://{settings.DB_USER}:{settings.DB_PASS}@{settings.DB_HOST}:{settings.DB_PORT}/{settings.DB_NAME}"
engine = create_async_engine(DATABASE_URL)
# Транзакция набор инструкций передаются в БД. 2 операции внутри одной транзакции, она атоморна, тоесть либо полностью обе выполняются либо вообще не выполняется

async_session_maker = sessionmaker(engine, class_=AsyncSession, expire_on_commit=False)

class Base(DeclarativeBase): # Всегда указывается, обязательно
    pass
