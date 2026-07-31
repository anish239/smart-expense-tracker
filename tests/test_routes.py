from fastapi.testclient import TestClient
from src.main import app

client = TestClient(app)


def test_add_expense():
    response = client.post(
        "/expenses",
        json={
            "title": "Coffee",
            "amount": 150,
            "category": "Food",
            "date": "2026-07-31",
        },
    )

    assert response.status_code == 201

    data = response.json()

    assert data["title"] == "Coffee"
    assert data["amount"] == 150
    assert data["category"] == "Food"
    assert data["id"] == 1


def test_get_all_expenses():
    client.post(
        "/expenses",
        json={
            "title": "Coffee",
            "amount": 150,
            "category": "Food",
            "date": "2026-07-31",
        },
    )

    response = client.get("/expenses")

    assert response.status_code == 200
    assert len(response.json()) == 1


def test_filter_by_category():
    client.post(
        "/expenses",
        json={
            "title": "Coffee",
            "amount": 150,
            "category": "Food",
            "date": "2026-07-31",
        },
    )

    client.post(
        "/expenses",
        json={
            "title": "Movie",
            "amount": 300,
            "category": "Entertainment",
            "date": "2026-07-31",
        },
    )

    response = client.get("/expenses?category=Food")

    assert response.status_code == 200
    assert len(response.json()) == 1
    assert response.json()[0]["category"] == "Food"


def test_summary():
    client.post(
        "/expenses",
        json={
            "title": "Coffee",
            "amount": 150,
            "category": "Food",
            "date": "2026-07-31",
        },
    )

    client.post(
        "/expenses",
        json={
            "title": "Movie",
            "amount": 300,
            "category": "Entertainment",
            "date": "2026-07-31",
        },
    )

    response = client.get("/expenses/summary")

    assert response.status_code == 200
    assert response.json()["total"] == 450


def test_delete_expense():
    client.post(
        "/expenses",
        json={
            "title": "Coffee",
            "amount": 150,
            "category": "Food",
            "date": "2026-07-31",
        },
    )

    response = client.delete("/expenses/1")

    assert response.status_code == 200

    response = client.get("/expenses")

    assert response.json() == []


def test_delete_non_existing_expense():
    response = client.delete("/expenses/999")

    assert response.status_code == 404