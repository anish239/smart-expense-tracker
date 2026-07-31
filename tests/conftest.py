import json
from pathlib import Path

import pytest
from fastapi.testclient import TestClient

from src.main import app

client = TestClient(app)

DATA_FILE = Path(__file__).resolve().parent.parent / "data" / "expenses.json"


@pytest.fixture(autouse=True)
def reset_data():
    """Reset the JSON file before each test."""
    with open(DATA_FILE, "w") as file:
        json.dump([], file)

    yield

    with open(DATA_FILE, "w") as file:
        json.dump([], file)