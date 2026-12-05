# Hafis Mohamed Portfolio (Python + React)

Full-stack conversion of the portfolio into a **Python FastAPI** backend and **React (Vite)** frontend.

## Structure

- `backend/` — FastAPI API serving portfolio data (`/api/portfolio`, `/api/skills`, `/api/projects`, `/api/health`) and optionally serving the built React `frontend/dist` bundle.
- `frontend/` — React + Vite application preserving the original layout, typography, colors, magnetic portrait card, scroll-linked marquee, character reveal, and sticky stacking project cards.

> **Portrait photo:** Place your `photo.webp` file inside `frontend/public/photo.webp` (and rebuild `frontend` if serving via FastAPI). If `photo.webp` is not present, the hero card renders a clean monogram fallback.

## Running in Development

### 1. Start the Python Backend (port 8000)

```powershell
cd backend
.\.venv\Scripts\python.exe -m uvicorn main:app --reload --port 8000
```

### 2. Start the React Frontend (port 5173)

```powershell
cd frontend
npm run dev
```

Open `http://localhost:5173` in your browser. Vite proxies `/api/*` requests to `http://127.0.0.1:8000`.

## Production Build (Served from Python)

```powershell
cd frontend
npm run build
cd ..\backend
.\.venv\Scripts\python.exe -m uvicorn main:app --port 8000
```
