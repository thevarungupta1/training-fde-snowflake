import os
from dotenv import load_dotenv
from sqlalchemy import URL, String, select, text
from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column

load_dotenv()
url = URL.create("postgresql+asyncpg",username="learner",password=os.environ["LAB_PASSWORD"],
                 host="127.0.0.1",port=55432,database="facilities")
engine = create_async_engine(url,pool_size=5,max_overflow=2)
Session = async_sessionmaker(engine, expire_on_commit=False)

class Base(DeclarativeBase):
    pass

class Ticket(Base):
    __tablename__ = "work_orders"
    id: Mapped[int] = mapped_column(primary_key=True)
    title: Mapped[str]
    building_id: Mapped[int]
    priority: Mapped[str]
    status: Mapped[str] = mapped_column(String, default="Open")

async def setup():
    async with engine.begin() as conn:
        await conn.execute(text("CREATE EXTENSION IF NOT EXISTS vector"))
        await conn.run_sync(Base.metadata.create_all)
    await engine.dispose()

if __name__ == "__main__":
    import asyncio
    asyncio.run(setup())
