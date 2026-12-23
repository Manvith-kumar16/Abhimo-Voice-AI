# Abhimo Voice AI

An intelligent AI receptionist for **Abhimo Technologies Private Limited, Mangaluru**, specializing in inventory and fixed asset management software for banks and financial institutions.

**Goal:** Build a zero-cost, open-source/free-tier AI call bot that answers calls, understands customer questions, delivers accurate company-specific responses via natural voice conversations, collects enquiries, and maintains conversation history.

---

## Current Status: Phase 2 — Company Knowledge Base

Completed phases:
- **Phase 1 — Project Initialization:** Modular FastAPI backend, React + Vite + Tailwind CSS frontend, environment configuration, CORS, and live health-check connectivity (`GET /api/v1/health`).
- **Phase 2 — Company Knowledge Base:** Verified public company documentation, 40 phone-friendly FAQs, AI receptionist safety policy, source & gap tracking metadata, a standard-library Python validator, and the read-only status endpoint (`GET /api/v1/knowledge/status`).

> Voice pipelines, AI models (LLM/STT/TTS), RAG/embeddings (ChromaDB/Sentence Transformers), SQLite persistence, and WebRTC are intentionally deferred to later phases.

---

## Planned Technology Stack

- **Frontend:** React, Vite, Tailwind CSS
- **Backend:** Python, FastAPI
- **LLM:** Groq free-tier API
- **Speech-to-Text:** Faster Whisper
- **Text-to-Speech:** Kokoro TTS
- **Voice Framework:** Pipecat
- **Knowledge Base:** ChromaDB & Sentence Transformers
- **Database:** SQLite
- **Real-time Communication:** WebRTC

---

## Folder Structure

```text
Abhimo-Voice-AI/
├── backend/
│   ├── app/
│   │   ├── api/
│   │   │   ├── routes/
│   │   │   │   ├── __init__.py
│   │   │   │   ├── health.py
│   │   │   │   └── knowledge.py
│   │   │   └── __init__.py
│   │   ├── core/
│   │   │   ├── __init__.py
│   │   │   └── config.py
│   │   ├── services/
│   │   │   ├── __init__.py
│   │   │   └── knowledge_base.py
│   │   ├── __init__.py
│   │   └── main.py
│   ├── .env.example
│   └── requirements.txt
├── frontend/
│   ├── src/
│   │   ├── components/
│   │   │   └── StatusCard.jsx
│   │   ├── services/
│   │   │   └── api.js
│   │   ├── App.jsx
│   │   ├── index.css
│   │   └── main.jsx
│   ├── .env.example
│   ├── index.html
│   ├── package.json
│   └── vite.config.js
├── knowledge_base/
│   ├── company/
│   │   ├── overview.md
│   │   ├── products.md
│   │   ├── services.md
│   │   ├── industries.md
│   │   ├── contact.md
│   │   └── support.md
│   ├── faqs/
│   │   └── faqs.json
│   ├── policies/
│   │   └── assistant_policy.md
│   ├── metadata/
│   │   ├── sources.json
│   │   └── missing_information.json
│   └── README.md
├── .gitignore
└── README.md
```

---

## Prerequisites

- **Python** 3.10+
- **Node.js** 18+ (npm included)
- **Git**

---

## Environment Configuration

Copy each `.env.example` file to `.env` and adjust values if needed (`.env` files are gitignored):

```powershell
Copy-Item backend\.env.example backend\.env
Copy-Item frontend\.env.example frontend\.env
```

### Backend (`backend/.env`)

| Variable | Description | Default |
|---|---|---|
| `APP_NAME` | Service display name | `Abhimo Voice AI` |
| `APP_VERSION` | API version string | `0.1.0` |
| `ENVIRONMENT` | Runtime environment | `development` |
| `DEBUG` | FastAPI debug mode | `true` |
| `HOST` | Bind host | `127.0.0.1` |
| `PORT` | Bind port | `8000` |
| `API_V1_PREFIX` | Base route prefix | `/api/v1` |
| `CORS_ORIGINS` | Comma-separated allowed origins | `http://localhost:5173,http://127.0.0.1:5173` |

### Frontend (`frontend/.env`)

| Variable | Description | Default |
|---|---|---|
| `VITE_API_BASE_URL` | Backend base URL | `http://127.0.0.1:8000` |
| `VITE_API_V1_PREFIX` | Backend API prefix | `/api/v1` |

---

## Setup & Running Locally (Windows PowerShell)

### 1. Backend (FastAPI)

```powershell
cd backend
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
uvicorn app.main:app --reload --host 127.0.0.1 --port 8000
```

- Root endpoint: http://127.0.0.1:8000/
- Health check: http://127.0.0.1:8000/api/v1/health
- Knowledge base status: http://127.0.0.1:8000/api/v1/knowledge/status
- Interactive API docs (Swagger): http://127.0.0.1:8000/docs

To run the standalone knowledge base validator (standard library only):

```powershell
cd backend
.\.venv\Scripts\python.exe -m app.services.knowledge_base
```

### 2. Frontend (React + Vite + Tailwind CSS)

Open a second terminal:

```powershell
cd frontend
npm install
npm run dev
```

- Frontend URL: http://127.0.0.1:5173

To create a production build:

```powershell
cd frontend
npm run build
```

---

## Knowledge Base

Structured company content lives in `knowledge_base/`:
- `company/` — Markdown profiles covering overview, products, services, industries, contact details, and support.
- `faqs/faqs.json` — 40 customer FAQs with `id`, `category`, `question`, `alternative_questions`, `answer`, `source`, and `verification_status`.
- `policies/assistant_policy.md` — Receptionist identity, tone, privacy, consent, action-honesty, and prompt-injection rules.
- `metadata/sources.json` — Official URLs, retrieval dates, and access statuses.
- `metadata/missing_information.json` — Gaps and conflicting public facts requiring direct company confirmation.

See [knowledge_base/README.md](knowledge_base/README.md) for maintenance guidelines.

---

## Verification

1. Run `python -m app.services.knowledge_base` from `backend/` and confirm `"status": "ok"` with zero errors, empty documents, or duplicates.
2. Start the backend and confirm:
   - `GET http://127.0.0.1:8000/api/v1/health` returns JSON with `"status": "ok"`.
   - `GET http://127.0.0.1:8000/api/v1/knowledge/status` returns aggregate knowledge base counts with HTTP `200`.
3. Start the frontend and open http://127.0.0.1:5173.
4. Confirm the **Backend Connection Status** card displays **Connected** along with the service name, version, environment, and response latency.
