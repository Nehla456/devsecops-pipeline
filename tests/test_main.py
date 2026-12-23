import pytest
from fastapi.testclient import TestClient

from app.main import app, services

client = TestClient(app)


@pytest.fixture(autouse=True)
def empty_services():
    services.clear()


def test_health_returns_ok():
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json() == {"status": "ok"}

def test_create_service():
    response = client.post("/services", json={"name": "payments", "owner": "team-a"})

    assert response.status_code == 201
    assert response.json() == {'name': 'payments', 'owner': 'team-a'}

def test_duplicate_service_is_refused():
    client.post("/services", json={"name": "payments", "owner": "team-a"})
    response = client.post("/services", json={"name": "payments", "owner": "team-a"})

    assert response.status_code == 409

def test_missing_service_returns_404():
    response = client.get("/services/payments")
    
    assert response.status_code == 404