# 🍳 IntelliChef

AI-powered recipe recommendation and meal planning platform.

## Project Structure

```
IntelliChef/
├── frontend/          # Angular web application
├── backend/           # FastAPI REST API
├── ingestion/         # Python data ingestion scripts
├── .env.example       # Root environment variables template
└── README.md          # This file
```

## Tech Stack

| Layer      | Technology         |
|------------|--------------------|
| Frontend   | Angular 19         |
| Backend    | FastAPI (Python)   |
| Ingestion  | Python scripts     |
| Database   | PostgreSQL         |
| Search     | Qdrant (Vector DB) |

## 🐳 Docker Deployment

The entire stack (Frontend, Backend, and Qdrant) can be launched using Docker Compose:

1.  **Environment Setup**:
    *   Ensure all `.env` files are created in `/frontend` and `/backend` based on the `.env.example` templates.
2.  **Build and Start**:
    ```bash
    docker-compose up --build
    ```
3.  **Access**:
    *   **Frontend**: `http://localhost`
    *   **Backend API**: `http://localhost:8000`
    *   **Qdrant Dashboard**: `http://localhost:6333/dashboard`

## Getting Started

### Prerequisites

- **Node.js** >= 20.x and **npm** >= 10.x
- **Python** >= 3.11
- **PostgreSQL** >= 15
- **Angular CLI** (`npm install -g @angular/cli`)

### 1. Clone & configure environment

```bash
cp .env.example .env
cp frontend/.env.example frontend/.env
cp backend/.env.example backend/.env
cp ingestion/.env.example ingestion/.env
```

Edit each `.env` file with your local configuration.

### 2. Frontend

```bash
cd frontend
npm install
ng serve
```

The app will be available at `http://localhost:4200`.

### 3. Backend

```bash
cd backend
python -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

The API will be available at `http://localhost:8000`.
API docs at `http://localhost:8000/docs`.

### 4. Ingestion

```bash
cd ingestion
python -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python scripts/run_pipeline.py
```

## Environment Variables

See `.env.example` files in each directory for required configuration.

## License

MIT
