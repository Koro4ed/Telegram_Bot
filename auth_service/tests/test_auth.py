import pytest
import uuid
from httpx import AsyncClient, ASGITransport
from app.main import app


@pytest.mark.asyncio
async def test_register_and_login():
    transport = ASGITransport(app=app)

    email = f"test_{uuid.uuid4()}@email.com"

    async with AsyncClient(transport=transport, base_url="http://test") as ac:
        resp = await ac.post("/auth/register", params={
            "email": email,
            "password": "1234"
        })
        assert resp.status_code == 200

        resp = await ac.post("/auth/login", params={
            "email": email,
            "password": "1234"
        })
        assert resp.status_code == 200
        token = resp.json()["access_token"]
