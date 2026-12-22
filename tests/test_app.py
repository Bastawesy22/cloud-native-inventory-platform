import pytest

from app import create_app


@pytest.fixture()
def client():
    app = create_app(
        {"TESTING": True, "SQLALCHEMY_DATABASE_URI": "sqlite:///:memory:"}
    )
    return app.test_client()


def test_health(client):
    response = client.get("/health")
    assert response.status_code == 200
    assert response.get_json() == {"status": "ok"}


def test_create_and_list_item(client):
    response = client.post(
        "/api/items",
        json={"name": "Laptop", "quantity": 5, "price_cents": 4500000},
    )
    assert response.status_code == 201

    response = client.get("/api/items")
    items = response.get_json()
    assert len(items) == 1
    assert items[0]["name"] == "Laptop"


def test_create_item_validation(client):
    response = client.post("/api/items", json={"quantity": -1})
    assert response.status_code == 400
