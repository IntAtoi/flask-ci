import pytest

from app.routes import items

AUTH = ("admin", "1111")


# авторизація
def test_no_auth(client):
    assert client.get("/items").status_code == 401


def test_wrong_password(client):
    assert client.get("/items", auth=("admin", "0000")).status_code == 401


# GET
def test_get_items(client):
    response = client.get("/items", auth=AUTH)
    assert response.status_code == 200
    assert len(response.get_json()["items"]) == 2


def test_get_item(client):
    response = client.get("/items/1", auth=AUTH)
    assert response.get_json()["item"]["name"] == "Laptop"


def test_get_item_not_found(client):
    assert client.get("/items/99", auth=AUTH).status_code == 404


# POST
def test_create_item(client):
    response = client.post("/items", json={"name": "Keyboard", "price": 75}, auth=AUTH)
    assert response.status_code == 201
    assert response.get_json()["item"]["id"] == 3
    assert 3 in items


@pytest.mark.parametrize("body", [
    {},
    {"name": 5},
    {"name": "A", "price": -1},
    {"name": "A", "price": True},
    {"name": "A", "color": 1},
    {"name": "A", "id": "3"},
    {"name": "A", "id": 1},
    ["not", "an", "object"],
])
def test_create_item_bad_data(client, body):
    assert client.post("/items", json=body, auth=AUTH).status_code == 400


# PUT
def test_update_item(client):
    response = client.put("/items/1", json={"price": 999}, auth=AUTH)
    assert response.status_code == 200
    assert items[1]["price"] == 999
    assert items[1]["name"] == "Laptop"


def test_update_item_not_found(client):
    assert client.put("/items/99", json={"price": 1}, auth=AUTH).status_code == 404


def test_update_item_bad_data(client):
    assert client.put("/items/1", json={"size": 10}, auth=AUTH).status_code == 400


# DELETE
def test_delete_item(client):
    assert client.delete("/items/1", auth=AUTH).status_code == 200
    assert 1 not in items


def test_delete_item_not_found(client):
    assert client.delete("/items/99", auth=AUTH).status_code == 404


# метод не дозволений
def test_method_not_allowed(client):
    assert client.patch("/items", auth=AUTH).status_code == 405


def test_stats_empty(client):
    assert client.get("/api/stats", auth=AUTH).status_code == 400


def test_stats_invalid(client):
    assert client.get("/api/stats?v=x", auth=AUTH).status_code == 400


def test_stats_one(client):
    r = client.get("/api/stats?v=5", auth=AUTH)
    assert r.get_json()["variance"] == 0


def test_stats_many(client):
    r = client.get("/api/stats?v=2&v=4", auth=AUTH)
    assert r.get_json() == {
        "count": 2,
        "mean": 999,
        "min": 2,
        "max": 4,
        "variance": 2
    }
