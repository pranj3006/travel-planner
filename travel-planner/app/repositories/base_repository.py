from typing import Generic, TypeVar

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from abc import ABC
from app.db.base import Base

ModelType = TypeVar("ModelType", bound=Base)




class BaseRepository(Generic[ModelType], ABC):

    model: type[ModelType]

    def __init__(self, session: AsyncSession):
        self.session = session

    async def get_by_id(self, entity_id: int) -> ModelType | None:
        stmt = select(self.model).where(self.model.id == entity_id)
        result = await self.session.execute(stmt)
        return result.scalar_one_or_none()

    async def get_all(
        self,
        skip: int = 0,
        limit: int = 100,
    ) -> list[ModelType]:
        stmt = (
            select(self.model)
            .offset(skip)
            .limit(limit)
        )

        result = await self.session.execute(stmt)

        return list(result.scalars().all())

    async def create(
        self,
        entity: ModelType,
    ) -> ModelType:
        self.session.add(entity)
        await self.session.flush()
        await self.session.refresh(entity)
        return entity

    async def update(
        self,
        entity: ModelType,
    ) -> ModelType:        
        await self.session.refresh(entity)
        return entity

    async def delete(
        self,
        entity: ModelType,
    ) -> None:
        await self.session.delete(entity)        