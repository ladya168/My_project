from fastapi import HTTPException
from sqlalchemy.ext.asyncio import async_sessionmaker, create_async_engine
from sqlalchemy.orm import mapped_column, Mapped, DeclarativeBase
from config import settings

engine = create_async_engine(settings.db_url)

class Base(DeclarativeBase):
    pass

class Goods(Base):
    __tablename__ = "Goods"
    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str]
    description: Mapped[str | None]
    quantity: Mapped[int]
    price: Mapped[float]

Session = async_sessionmaker(engine)

def identification(data):
    if not data:
        raise HTTPException(status_code=404, detail="Item not found")

async def start_db():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

async def close_db():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.drop_all)



