import pytest
from fastapi.testclient import TestClient
from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker
from main import app, session
from database import Base

@pytest.fixture
def client():
    engine = create_async_engine("sqlite+aiosqlite://")
    async def temporary():
        async with engine.begin() as conn:
            await conn.run_sync(Base.metadata.create_all)
        async with async_sessionmaker(engine, expire_on_commit=False)() as db:
            yield db
    app.dependency_overrides[session] = temporary
    try:
        with TestClient(app) as test:
            try:
                yield test
            finally:
                test.portal.call(engine.dispose)
    finally:
        app.dependency_overrides.pop(session, None)
