# IntelliChef Backend

FastAPI-based REST API for IntelliChef.

## Structure

```
backend/
├── app/
│   ├── core/          # Config, database, security utilities
│   ├── models/        # SQLAlchemy ORM models
│   ├── schemas/       # Pydantic request/response schemas
│   ├── routers/       # API route handlers
│   ├── services/      # Business logic layer
│   └── main.py        # FastAPI application entry point
├── tests/             # Test suite
├── requirements.txt   # Python dependencies
└── .env.example       # Environment variables template
```

## Quick Start

```bash
python -m venv .venv
.venv\Scripts\activate       # Windows
pip install -r requirements.txt
uvicorn app.main:app --reload
```

API docs → `http://localhost:8000/docs`
