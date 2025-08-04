from app.database import async_session_maker
from sqlalchemy import select

class BaseDAO:
    model = None

    @classmethod
    async def find_all(cls):
        async with async_session_maker() as session:
            query = select(cls.model.__table__.columns) # вот так лучше для pydantic
            # query = select(cls.model) # вот так лучше для scalars
            execution = await session.execute(query)
            result = execution.mappings().all() # получение результата ЛУЧШЕ ДЛЯ PYDANTIC
            # result = execution.scalars().all() # получение результата НАДО УБРАТЬ .__table__.columns
            return result
        
    @classmethod
    async def find_by_id(cls, model_id: int):
        async with async_session_maker() as session:
            # query = select(cls.model.__table__.columns).filter_by(id=model_id) # если используется это, то scalar не будет работать
            query = select(cls.model).filter_by(id=model_id) # с этим работает scalars
            execution = await session.execute(query)
            # result = execution.mappings().all()
            result = execution.scalars().one_or_none()
            return result
        
    @classmethod
    async def fine_one_or_none(cls, **filter_by):
        async with async_session_maker() as session:
            query = select(cls.model).filter_by(**filter_by) # для scalars без .__table__.columns
            execution = await session.execute(query)
            result = execution.scalar_one_or_none()
            return result
        
    @classmethod
    async def find_by_filter(cls, **filter_by):
        async with async_session_maker() as session:
            query = select(cls.model.__table__.columns).filter_by(**filter_by)
            execution = await session.execute(query)
            result = execution.mappings().all()
            # result = execution.scalars().all()
            return result
        