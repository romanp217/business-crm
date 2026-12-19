# Business CRM API

[![CI](https://github.com/romanp217/business-crm/actions/workflows/ci.yml/badge.svg)](https://github.com/romanp217/business-crm/actions/workflows/ci.yml)
![Python](https://img.shields.io/badge/Python-3.12-blue)
![FastAPI](https://img.shields.io/badge/FastAPI-0.136-009688)
![License](https://img.shields.io/badge/License-MIT-lightgrey)

A REST API for managing customers and their invoices, built with **FastAPI**, **SQLAlchemy 2** and **Alembic**.
It covers the backend of a small CRM: validated input, relational data with cascading deletes,
versioned database migrations and an automated test suite that runs on every push.

## Features

- Full CRUD for customers and invoices (`GET`, `POST`, `PATCH`, `DELETE`)
- Request and response validation with Pydantic schemas (unique emails, positive amounts)
- Proper HTTP status codes: `201`, `204`, `400`, `404`, `409`, `422`
- One-to-many relationship: list a customer's invoices; deleting a customer removes their invoices
- Pagination with `skip` / `limit`
- Schema managed by Alembic migrations; database URL set through `DATABASE_URL`
  (SQLite by default, PostgreSQL-ready)
- Pytest suite on an isolated in-memory database, run by GitHub Actions on every push

## Quick start

```bash
git clone https://github.com/romanp217/business-crm.git
cd business-crm
python3 -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
alembic upgrade head             # create the database schema
uvicorn app.main:app --reload
```

Open <http://127.0.0.1:8000/docs> for the interactive API documentation.

## API

| Method   | Endpoint                   | Description                          |
|----------|----------------------------|--------------------------------------|
| `GET`    | `/customers`               | List customers (`skip`, `limit`)     |
| `POST`   | `/customers`               | Create a customer                    |
| `GET`    | `/customers/{id}`          | Get one customer                     |
| `PATCH`  | `/customers/{id}`          | Update a customer                    |
| `DELETE` | `/customers/{id}`          | Delete a customer and their invoices |
| `GET`    | `/customers/{id}/invoices` | List a customer's invoices           |
| `GET`    | `/invoices`                | List invoices (`skip`, `limit`)      |
| `POST`   | `/invoices`                | Create an invoice                    |
| `GET`    | `/invoices/{id}`           | Get one invoice                      |
| `PATCH`  | `/invoices/{id}`           | Update an invoice                    |
| `DELETE` | `/invoices/{id}`           | Delete an invoice                    |
| `GET`    | `/health`                  | Health check                         |

Example:

```bash
curl -X POST http://127.0.0.1:8000/customers \
  -H "Content-Type: application/json" \
  -d '{"name": "Maria Papadopoulou", "email": "maria@example.com", "phone": "+30 2310 000000"}'
```

## Tests

```bash
pip install -r requirements-dev.txt
pytest
```

## Project structure

```
business-crm/
├── app/
│   ├── main.py            # FastAPI app and router registration
│   ├── models/            # SQLAlchemy models and database session
│   ├── schemas/           # Pydantic request/response schemas
│   └── routers/           # Customer and invoice endpoints
├── alembic/versions/      # Database migrations
├── tests/                 # Pytest suite
└── .github/workflows/     # CI pipeline
```

## Next steps

- Authentication (OAuth2 / JWT)
- Invoice status (draft / sent / paid) and PDF export
- Docker Compose setup with PostgreSQL

## License

[MIT](LICENSE)
