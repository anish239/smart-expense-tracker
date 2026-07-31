# Smart Expense Tracker API

A REST API built with **FastAPI** to manage personal expenses. The API allows users to create, retrieve, filter, summarize, and delete expenses. Data is stored locally in a JSON file, so no database setup is required.

## Features

- Add a new expense
- View all expenses
- Filter expenses by category
- Calculate total expenses (overall or by category)
- Delete an expense
- Interactive Swagger/OpenAPI documentation

## Project Structure

```
smart-expense-tracker/
├── README.md
├── AI_NOTES.md
├── requirements.txt
├── data/
│   └── expenses.json
├── src/
│   ├── main.py
│   ├── models.py
│   ├── routes.py
│   ├── storage.py
│   └── utils.py
└── tests/
    ├── conftest.py
    └── test_routes.py
```

## Requirements

- Python 3.12 or later

## Installation

Create and activate a virtual environment.

### Windows

```bash
python -m venv venv
venv\Scripts\activate
```

Install dependencies.

```bash
pip install -r requirements.txt
```

## Run the Server

```bash
uvicorn src.main:app --reload
```

The API will be available at:

- API: http://127.0.0.1:8000
- Swagger UI: http://127.0.0.1:8000/docs
- OpenAPI JSON: http://127.0.0.1:8000/openapi.json

## Run the Tests

```bash
pytest
```

## API Endpoints

| Method | Endpoint                          | Description                 |
| ------ | --------------------------------- | --------------------------- |
| GET    | `/`                               | Welcome endpoint            |
| GET    | `/health`                         | Health check                |
| POST   | `/expenses`                       | Add a new expense           |
| GET    | `/expenses`                       | Get all expenses            |
| GET    | `/expenses?category=Food`         | Filter expenses by category |
| GET    | `/expenses/summary`               | Get total expenses          |
| GET    | `/expenses/summary?category=Food` | Get total for a category    |
| DELETE | `/expenses/{id}`                  | Delete an expense           |

## Data Storage

Expenses are stored in `data/expenses.json`. IDs are generated automatically and increment for each new expense.

## Testing

The project uses **pytest** along with FastAPI's `TestClient`. The test suite resets the JSON file before each test to ensure tests are independent and repeatable.
