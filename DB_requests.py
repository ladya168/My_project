from DataBase import Session, Goods, identification
from sqlalchemy import select
from schemas import ItemDep, ItemPutDep


async def get_tables():
    async with Session() as session:
        query = (select(Goods))
        results = await session.execute(query)
        return results.scalars().all()

async def get_item_to_id(id_item: int):
    async with Session() as session:
        query = (select(Goods).where(Goods.id == id_item))
        results = await session.execute(query)

        identification(results)

        return results.scalars().all()

async def post_item(data: ItemDep):
    async with Session() as session:
        item_d = data.model_dump()
        item = Goods(**item_d)
        session.add(item)
        await session.commit()

async def put_item(data: ItemPutDep):
    async with Session() as session:
        stmt = select(Goods).where(Goods.id == data.id)
        results = await session.execute(stmt)
        old_item = results.scalars().one_or_none()

        identification(old_item)

        item_d = data.model_dump()
        for key, value in item_d.items():
            if value:
                setattr(old_item, key, value)
        await session.commit()
        return data.id

async def delete_item(id_item: int):
    async with Session() as session:
        stmt = select(Goods).where(Goods.id == id_item)
        results = await session.execute(stmt)
        item = results.scalars().one_or_none()

        identification(item)

        await session.delete(item)
        await session.commit()
        return item.id


