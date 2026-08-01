import json
import tempfile
import pytest

from src.app import app


@pytest.fixture
def client():
    app.config["TESTING"] = True

    with app.test_client() as client:
        yield client


def test_home(client):
    response = client.get("/")

    assert response.status_code == 200


def test_add_expense(client):
    data = {
        "id": 1,
        "title": "Lunch",
        "amount": 250,
        "category": "Food",
        "date": "2026-07-31"
    }

    response = client.post(
        "/expenses",
        json=data
    )

    assert response.status_code in [200, 201]


def test_get_expenses(client):
    response = client.get("/expenses")

    assert response.status_code == 200


def test_total_expenses(client):
    response = client.get("/expenses/total")

    assert response.status_code == 200