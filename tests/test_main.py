import asyncio

from httpx import ASGITransport, AsyncClient

from src.main import app


async def get_response(path):
    async with AsyncClient(
        transport=ASGITransport(app=app),
        base_url="http://test",
    ) as client:
        return await client.get(path)


def test_health():
    response = asyncio.run(get_response("/health"))

    assert response.status_code == 200
    assert response.json() == {"status": "oK"}


def test_ready():
    response = asyncio.run(get_response("/ready"))

    assert response.status_code == 200
    assert response.json() == {"status": "ready"}

def test_info():
    response = asyncio.run(get_response("/api/info"))

    assert response.status_code == 200

    data = response.json()

    assert "version" in data
    assert "environment" in data
    assert "pod" in data
    assert "node" in data

    assert isinstance(data["uptime"], int)
    assert data["uptime"] >= 0

def test_metrics():
    response = asyncio.run(get_response("/metrics"))

    assert response.status_code == 200
    assert "demo_requests_total" in response.text

def test_home():
    response = asyncio.run(get_response("/"))

    assert response.status_code == 200
    assert "Kubernetes Demo" in response.text