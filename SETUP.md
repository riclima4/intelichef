# 🛠️ IntelliChef — Full Stack Setup Guide

This guide provides step-by-step instructions to get the entire IntelliChef ecosystem up and running.

---

## 📋 Prerequisites

Before starting, ensure you have the following installed:
- **Docker & Docker Compose** (Highly Recommended)
- **Node.js** (v20+)
- **Python** (3.11+)
- **Git**

---

## 🔐 1. Supabase Setup (Authentication & DB)

IntelliChef uses Supabase for user authentication and storing chat history.

1.  **Create a Project**: Go to [Supabase](https://supabase.com/) and create a new project.
2.  **Get API Keys**:
    *   Go to **Project Settings > API**.
    *   Copy the `Project URL` and the `anon` public key.
    *   Paste these into `frontend/.env` and `backend/.env`.
3.  **Run SQL Migrations**:
    *   Go to the **SQL Editor** in your Supabase dashboard.
    *   Copy the content from `supabase/migrations/20240423_initial_schema.sql` and run it.
    *   Copy the content from `supabase/migrations/20240423_add_message_metadata.sql` and run it.
4.  **Enable Auth**:
    *   Go to **Authentication > Providers**.
    *   Ensure **Email** is enabled. Disable "Confirm Email" for faster local testing if desired.

---

## 🤖 2. AI & Vector Search Setup

### Mistral AI
1.  Sign up at [Mistral AI](https://console.mistral.ai/).
2.  Create an API Key.
3.  Add it to `backend/.env` as `MISTRAL_API_KEY`.

### Qdrant (Vector Database)
*   **With Docker**: Run `docker-compose up qdrant -d`.
*   **Dashboard**: Access at `http://localhost:6333/dashboard`.
*   **Collection**: The ingestion script will automatically create the `recipes` collection.

---

## 🏗️ 3. Service Configuration

You must create `.env` files for each service. Use the provided `.env.example` files as templates.

### Root `.env`
Used for global reference.

### Backend (`/backend/.env`)
```env
SUPABASE_URL=your_supabase_url
SUPABASE_ANON_KEY=your_supabase_anon_key
MISTRAL_API_KEY=your_mistral_api_key
MISTRAL_MODEL=mistral-large-latest
QDRANT_URL=http://qdrant:6333 (if using docker) or http://localhost:6333
```

### Frontend (`/frontend/.env`)
```env
SUPABASE_URL=your_supabase_url
SUPABASE_ANON_KEY=your_supabase_anon_key
API_BASE_URL=http://localhost:8000
```

---

## 🚀 4. Running the Application

### Option A: The "Quick Start" (Docker Compose)
This will launch everything except the ingestion script.
```bash
docker-compose up --build
```

### Option B: Manual Development Mode

#### 1. Start Qdrant
```bash
docker run -p 6333:6333 qdrant/qdrant
```

#### 2. Run Ingestion Pipeline
Add your recipe PDFs to `ingestion/data/recipes/`, then:
```bash
cd ingestion
pip install -r requirements.txt
python scripts/run_pipeline.py
```

#### 3. Start Backend
```bash
cd backend
pip install -r requirements.txt
uvicorn app.main:app --reload
```

#### 4. Start Frontend
```bash
cd frontend
npm install
npm run dev
```

---

## ❓ Troubleshooting

*   **CORS Errors**: Ensure `ALLOWED_ORIGINS` in `backend/app/core/config.py` includes `http://localhost:4200` (or your frontend port).
*   **Supabase Auth Issues**: Ensure your Supabase project's **Site URL** (under Authentication > URL Configuration) matches your frontend URL.
*   **Vector Search returns nothing**: Make sure you have run the `ingestion` script and that your PDFs actually contain text (not just images).

---

## 🎯 Important Locations to Customize

*   **AI Personality**: Modify the system prompt in `backend/app/services/llm_service.py`.
*   **UI Branding**: Change the colors in `frontend/src/index.css` (Tailwind tokens).
*   **Data Structure**: Update `frontend/src/app/core/models/database.models.ts` if you change the Supabase schema.
