import httpx
import pytest

from backend.main import app


@pytest.mark.asyncio
async def test_root_and_health_routes():
    async with httpx.AsyncClient(
        transport=httpx.ASGITransport(app=app),
        base_url="http://test",
    ) as client:
        root = await client.get("/")
        health = await client.get("/health")

    assert root.status_code == 200
    assert root.json() == {"message": "API работает!"}
    assert health.status_code == 200
    assert health.json() == {"status": "ok"}
