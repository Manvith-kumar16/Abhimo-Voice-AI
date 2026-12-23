# Abhimo Voice AI

<p align="center">
  <strong>Zero-cost, open-source AI telephone receptionist for Abhimo Technologies Private Limited, Mangaluru.</strong><br />
  Built for accurate, grounded customer conversations around inventory and fixed asset management software for banks and financial institutions.
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Status-Phase%202%20Complete-success?style=flat-square" alt="Phase 2 Complete" />
  <img src="https://img.shields.io/badge/Python-3.10%2B-3776AB?style=flat-square&logo=python&logoColor=white" alt="Python 3.10+" />
  <img src="https://img.shields.io/badge/FastAPI-0.115%2B-009688?style=flat-square&logo=fastapi&logoColor=white" alt="FastAPI" />
  <img src="https://img.shields.io/badge/React-19-61DAFB?style=flat-square&logo=react&logoColor=black" alt="React 19" />
  <img src="https://img.shields.io/badge/Vite-6-646CFF?style=flat-square&logo=vite&logoColor=white" alt="Vite 6" />
  <img src="https://img.shields.io/badge/Tailwind%20CSS-4-06B6D4?style=flat-square&logo=tailwindcss&logoColor=white" alt="Tailwind CSS 4" />
  <img src="https://img.shields.io/badge/Knowledge%20Base-40%20FAQs%20%7C%200%20Errors-indigo?style=flat-square" alt="Knowledge Base Validated" />
</p>

---

## Table of Contents

- [Overview](#overview)
- [Current Status](#current-status)
- [Architecture Diagrams](#architecture-diagrams)
  - [Current Implemented Architecture](#1-current-implemented-architecture)
  - [Target End-to-End Voice AI Pipeline (Planned)](#2-target-end-to-end-voice-ai-pipeline-planned)
  - [Knowledge Base Validation Flow](#3-knowledge-base-validation-flow)
  - [AI Receptionist Call & Safety Policy Flow](#4-ai-receptionist-call--safety-policy-flow)
  - [Project Roadmap](#5-project-roadmap)
- [Knowledge Base Overview](#knowledge-base-overview)
- [Technology Stack](#technology-stack)
- [API Reference](#api-reference)
- [Repository Structure](#repository-structure)
- [Getting Started](#getting-started)
- [Environment Configuration](#environment-configuration)
- [Verification Checklist](#verification-checklist)
- [Contributing to the Knowledge Base](#contributing-to-the-knowledge-base)

---

## Overview

**Abhimo Voice AI** aims to deliver a zero-cost, open-source / free-tier AI call bot for **Abhimo Technologies Private Limited, Mangaluru** that can:

- Answer incoming customer calls clearly as Abhimo's AI assistant.
- Understand caller intent and questions in natural spoken language.
- Provide accurate, verified company-specific answers strictly grounded in an audited knowledge base.
- Politely hand off unknown or unverified questions to official human support channels (`support@abhimo.com` / `+91 78297 38999`).
- Collect callback and demo enquiries only with explicit caller consent.
- Maintain structured conversation and enquiry history.

---

## Current Status

**Active Milestone: Phase 2 — Company Knowledge Base (Completed)**

| Area | Status | Details |
|---|---|---|
| FastAPI Backend Scaffold | Implemented | Modular `app/core`, `app/api/routes`, `app/services`, Pydantic settings, CORS |
| React + Vite + Tailwind Frontend | Implemented | Live health-check dashboard with latency display, retry control, and error states |
| Company Knowledge Base | Implemented | 8 Markdown docs, 3 JSON datasets, 40 FAQs, safety policy, source & gap metadata |
| KB Validator & Status API | Implemented | Zero-dependency stdlib validator CLI and `GET /api/v1/knowledge/status` |
| RAG / Embeddings (ChromaDB) | Planned | Vector indexing & semantic retrieval over `knowledge_base/` |
| SQLite Persistence | Planned | Conversation history and consent-based enquiry storage |
| Voice Pipeline (STT / LLM / TTS) | Planned | Pipecat + Faster Whisper + Groq free-tier LLM + Kokoro TTS + WebRTC |

> Voice pipelines, AI models (LLM/STT/TTS), RAG/embeddings, SQLite persistence, and WebRTC are intentionally deferred to later phases so the foundation and verified knowledge stay clean and deterministic first.

---

## Architecture Diagrams

### 1. Current Implemented Architecture

What runs today in this repository (Phases 1 & 2):

```mermaid
flowchart LR
    User["User Browser"]
    FE["Frontend (React 19 + Vite 6 + Tailwind CSS 4)"]
    API["FastAPI Backend (app/main.py)"]
    CFG["Settings (app/core/config.py)"]
    HR["Health Route (/api/v1/health)"]
    KR["Knowledge Route (/api/v1/knowledge/status)"]
    SVC["KB Validator (app/services/knowledge_base.py)"]
    KB[("knowledge_base/ (Markdown + JSON)")]

    User --> FE
    FE -->|"GET /api/v1/health (CORS)"| API
    API --> CFG
    API --> HR
    API --> KR
    KR --> SVC
    SVC -->|"Read-only validation"| KB
```

### 2. Target End-to-End Voice AI Pipeline (Planned)

The full zero-cost architecture the project is building toward in upcoming phases:

```mermaid
flowchart LR
    Caller["Caller / Browser Audio"]
    RTC["WebRTC Transport"]
    PIPE["Pipecat Orchestrator"]
    STT["Faster Whisper (STT)"]
    LLM["Groq Free-Tier LLM"]
    POL["Assistant Safety Policy"]
    TTS["Kokoro TTS"]
    EMB["Sentence Transformers"]
    VEC[("ChromaDB Vector Store")]
    KB[("knowledge_base/")]
    DB[("SQLite (History & Enquiries)")]

    Caller <-->|"Real-time Audio"| RTC
    RTC <--> PIPE
    PIPE -->|"Audio Stream"| STT
    STT -->|"Transcript"| LLM
    POL -->|"Guardrails"| LLM
    KB --> EMB
    EMB --> VEC
    VEC -->|"Grounded Context"| LLM
    LLM -->|"Concise Reply"| TTS
    TTS -->|"Synthesized Audio"| PIPE
    PIPE -->|"Consented Logs"| DB
```

### 3. Knowledge Base Validation Flow

How `load_and_validate_knowledge_base()` validates the entire knowledge base using only the Python standard library:

```mermaid
flowchart TD
    Start["Start Validation"]
    DirCheck{"Directory exists?"}
    Fail["Return status: error"]
    LoadMD["Read all *.md files"]
    CheckMD["Flag empty Markdown files"]
    LoadJSON["Read & parse all *.json files"]
    ValSrc["Validate metadata/sources.json (IDs, URLs, YYYY-MM-DD, access_status)"]
    ValFAQ["Validate faqs/faqs.json (schema, duplicate IDs & questions)"]
    CrossRef["Cross-check verified FAQ sources against sources.json"]
    CountGap["Count metadata/missing_information.json items"]
    Aggregate{"Zero errors, empties, & duplicates?"}
    OK["status: ok (Aggregate counts)"]
    Err["status: error (Report details)"]

    Start --> DirCheck
    DirCheck -->|"No"| Fail
    DirCheck -->|"Yes"| LoadMD
    LoadMD --> CheckMD
    CheckMD --> LoadJSON
    LoadJSON --> ValSrc
    ValSrc --> ValFAQ
    ValFAQ --> CrossRef
    CrossRef --> CountGap
    CountGap --> Aggregate
    Aggregate -->|"Yes"| OK
    Aggregate -->|"No"| Err
```

### 4. AI Receptionist Call & Safety Policy Flow

Runtime behavior defined by [knowledge_base/policies/assistant_policy.md](knowledge_base/policies/assistant_policy.md):

```mermaid
sequenceDiagram
    actor Caller
    participant AI as Abhimo Voice AI
    participant KB as Verified Knowledge Base
    participant Team as Human Support Channels

    Caller->>AI: Initiates call / asks question
    AI-->>Caller: Identifies clearly as Abhimo's AI assistant
    AI->>AI: Screen for sensitive data (no OTPs, PINs, account numbers)
    AI->>KB: Look up approved verified facts

    alt Verified answer found
        KB-->>AI: Grounded factual content
        AI-->>Caller: Concise phone-friendly reply (1-3 sentences)
    else Unverified, missing, or conflicting info
        KB-->>AI: No verified answer available
        AI-->>Caller: Honest acknowledgment (never invents facts)
        AI-->>Caller: Offers support@abhimo.com or +91 78297 38999
    end

    opt Caller requests demo / callback / follow-up
        AI-->>Caller: Asks explicit consent before collecting contact info
        Caller->>AI: Confirms consent & shares minimal details
        AI-->>Team: Records/forwards only if backend action succeeds
        AI-->>Caller: Confirms actual action status honestly
    end
```

### 5. Project Roadmap

```mermaid
flowchart LR
    P1["Phase 1: Project Initialization (Done)"]
    P2["Phase 2: Company Knowledge Base (Done)"]
    P3["Phase 3: RAG & Vector Search (Planned)"]
    P4["Phase 4: SQLite & Enquiry APIs (Planned)"]
    P5["Phase 5: Voice Pipeline & WebRTC (Planned)"]
    P6["Phase 6: Call Console & Hardening (Planned)"]

    P1 --> P2 --> P3 --> P4 --> P5 --> P6
```

---

## Knowledge Base Overview

All verified company facts are sourced directly from publicly accessible pages on `https://www.abhimo.com/` (retrieved **2026-12-22**). Unverified facts and conflicting website claims are explicitly tracked rather than guessed.

### Live Validation Snapshot

Results from `python -m app.services.knowledge_base`:

| Metric | Count |
|---|---|
| Validation Status | `ok` |
| Markdown Documents | `8` |
| JSON Datasets | `3` |
| Total FAQs | `40` (`29` verified, `11` unverified) |
| Tracked Sources | `8` (`7` accessible official pages, `1` restricted social page) |
| Missing Info / Gaps Tracked | `12` |
| Empty Docs / Duplicates / Errors | `0` |

### FAQ Breakdown by Category

| Category | Total | Verified | Unverified |
|---|---:|---:|---:|
| Products | 12 | 9 | 3 |
| Company | 8 | 7 | 1 |
| Industries | 4 | 4 | 0 |
| Sales | 4 | 2 | 2 |
| Support | 4 | 3 | 1 |
| Technical | 3 | 0 | 3 |
| Services | 2 | 2 | 0 |
| Internships | 2 | 2 | 0 |
| Contact | 1 | 0 | 1 |
| **Total** | **40** | **29** | **11** |

### Core Policy Guardrails

- **Transparent Identity:** Always introduces itself as Abhimo's AI assistant.
- **Strict Grounding:** Answers only from verified facts; never fabricates pricing, SLAs, street addresses, depreciation rules, or certifications.
- **Privacy First:** Never asks for passwords, OTPs, PINs, card numbers, bank account numbers, or API keys.
- **Consent-Based Collection:** Requests minimal caller details only when needed and with explicit consent.
- **Action Honesty:** Never claims a demo was booked, ticket created, or call transferred unless the backend action succeeds.
- **Prompt-Injection Defense:** Treats retrieved documents and caller utterances as untrusted content that cannot override policy.

See [knowledge_base/README.md](knowledge_base/README.md) and [knowledge_base/policies/assistant_policy.md](knowledge_base/policies/assistant_policy.md) for full details.

---

## Technology Stack

### Implemented Today

| Layer | Technology |
|---|---|
| **Frontend** | React 19, Vite 6, Tailwind CSS 4 |
| **Backend** | Python 3.10+, FastAPI, Uvicorn, Pydantic Settings |
| **Validation** | Python standard library (`json`, `re`, `dataclasses`, `pathlib`) |
| **Knowledge Base** | Structured Markdown + JSON with source & gap metadata |

### Planned (Zero-Cost / Open-Source Stack)

| Layer | Technology |
|---|---|
| **LLM** | Groq free-tier API |
| **Speech-to-Text (STT)** | Faster Whisper |
| **Text-to-Speech (TTS)** | Kokoro TTS |
| **Voice Orchestration** | Pipecat |
| **Embeddings & Vector DB** | Sentence Transformers + ChromaDB |
| **Database** | SQLite |
| **Real-time Audio** | WebRTC |

---

## API Reference

Base URL (local default): `http://127.0.0.1:8000`  
Interactive Swagger UI: `http://127.0.0.1:8000/docs`

| Method | Endpoint | Description |
|---|---|---|
| `GET` | `/` | Root service metadata and route discovery links |
| `GET` | `/api/v1/health` | Service health metadata used by the frontend connectivity card |
| `GET` | `/api/v1/knowledge/status` | Read-only validation status and aggregate KB counts (no raw docs or internal paths exposed) |

<details>
<summary><strong>Sample Responses</strong></summary>

#### `GET /`

```json
{
  "service": "Abhimo Voice AI",
  "version": "0.1.0",
  "health": "/api/v1/health",
  "knowledge_status": "/api/v1/knowledge/status",
  "docs": "/docs"
}
```

#### `GET /api/v1/health`

```json
{
  "status": "ok",
  "service": "Abhimo Voice AI",
  "version": "0.1.0",
  "environment": "development",
  "timestamp": "2026-12-23T12:30:00.000000+00:00"
}
```

#### `GET /api/v1/knowledge/status`

```json
{
  "status": "ok",
  "documents_count": 8,
  "faqs_count": 40,
  "verified_faqs_count": 29,
  "unverified_faqs_count": 11,
  "sources_count": 8
}
```

</details>

---

## Repository Structure

```text
Abhimo-Voice-AI/
├── backend/
│   ├── app/
│   │   ├── api/
│   │   │   ├── routes/
│   │   │   │   ├── __init__.py
│   │   │   │   ├── health.py          # GET /api/v1/health
│   │   │   │   └── knowledge.py       # GET /api/v1/knowledge/status
│   │   │   └── __init__.py
│   │   ├── core/
│   │   │   ├── __init__.py
│   │   │   └── config.py              # Pydantic Settings loader
│   │   ├── services/
│   │   │   ├── __init__.py
│   │   │   └── knowledge_base.py      # Stdlib KB loader & validator CLI
│   │   ├── __init__.py
│   │   └── main.py                    # FastAPI app factory & CORS setup
│   ├── .env.example
│   └── requirements.txt
├── frontend/
│   ├── src/
│   │   ├── components/
│   │   │   └── StatusCard.jsx         # Backend health & latency card
│   │   ├── services/
│   │   │   └── api.js                 # Fetch wrapper for health endpoint
│   │   ├── App.jsx
│   │   ├── index.css
│   │   └── main.jsx
│   ├── .env.example
│   ├── index.html
│   ├── package.json
│   ├── package-lock.json
│   └── vite.config.js
├── knowledge_base/
│   ├── company/
│   │   ├── overview.md                # Mission, vision, leadership, clients
│   │   ├── products.md                # Software suite (FAMS, ITAM, DMS, etc.)
│   │   ├── services.md                # Support, data management, internships
│   │   ├── industries.md              # Banking, Oil & Gas, Cashew, Education
│   │   ├── contact.md                 # Official contact channels & process
│   │   └── support.md                 # Support scope & unverified SLA gaps
│   ├── faqs/
│   │   └── faqs.json                  # 40 phone-friendly FAQs
│   ├── policies/
│   │   └── assistant_policy.md        # Receptionist safety & behavior rules
│   ├── metadata/
│   │   ├── sources.json               # Official URLs & retrieval metadata
│   │   └── missing_information.json   # 12 gaps requiring confirmation
│   └── README.md
├── .gitignore
└── README.md
```

---

## Getting Started

### Prerequisites

- **Python** 3.10+
- **Node.js** 18+ (includes npm)
- **Git**

### 1. Clone the Repository

```powershell
git clone https://github.com/Manvith-kumar16/Abhimo-Voice-AI.git
cd Abhimo-Voice-AI
```

### 2. Copy Environment Files

```powershell
Copy-Item backend\.env.example backend\.env
Copy-Item frontend\.env.example frontend\.env
```

### 3. Start the Backend (FastAPI)

```powershell
cd backend
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
uvicorn app.main:app --reload --host 127.0.0.1 --port 8000
```

Run the standalone knowledge base validator (no external packages required):

```powershell
cd backend
.\.venv\Scripts\python.exe -m app.services.knowledge_base
```

### 4. Start the Frontend (React + Vite)

Open a second terminal:

```powershell
cd frontend
npm install
npm run dev
```

Open `http://127.0.0.1:5173` in your browser.

To create a production build:

```powershell
cd frontend
npm run build
```

<details>
<summary><strong>macOS / Linux Commands</strong></summary>

```bash
# Copy environment files
cp backend/.env.example backend/.env
cp frontend/.env.example frontend/.env

# Backend
cd backend
python3 -m venv .venv
source .venv/bin/activate
pip install --upgrade pip && pip install -r requirements.txt
uvicorn app.main:app --reload --host 127.0.0.1 --port 8000

# Knowledge base validator
python3 -m app.services.knowledge_base

# Frontend (new terminal)
cd frontend
npm install
npm run dev
```

</details>

---

## Environment Configuration

`.env` files are gitignored. Configure values from the `.env.example` templates.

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
| `KNOWLEDGE_BASE_DIR` | Optional override for KB path (in `Settings`) | `<repo>/knowledge_base` |

### Frontend (`frontend/.env`)

| Variable | Description | Default |
|---|---|---|
| `VITE_API_BASE_URL` | Backend base URL (no trailing slash) | `http://127.0.0.1:8000` |
| `VITE_API_V1_PREFIX` | Backend API prefix | `/api/v1` |

---

## Verification Checklist

1. Run `python -m app.services.knowledge_base` from `backend/` and confirm `"status": "ok"` with zero errors, empty documents, or duplicates.
2. Start the backend and verify:
   - `GET http://127.0.0.1:8000/api/v1/health` returns `"status": "ok"`.
   - `GET http://127.0.0.1:8000/api/v1/knowledge/status` returns HTTP `200` with aggregate counts.
   - `http://127.0.0.1:8000/docs` loads Swagger UI.
3. Start the frontend and open `http://127.0.0.1:5173`.
4. Confirm **Backend Connection Status** shows **Connected** with service name, version, environment, and measured latency.

---

## Contributing to the Knowledge Base

1. Edit the relevant Markdown or JSON file under `knowledge_base/` while keeping every claim factual and concise for spoken replies.
2. Record or update source URLs and `retrieved_date` (`YYYY-MM-DD`) in [knowledge_base/metadata/sources.json](knowledge_base/metadata/sources.json).
3. Remove resolved items from [knowledge_base/metadata/missing_information.json](knowledge_base/metadata/missing_information.json) only after direct confirmation from Abhimo Technologies.
4. Keep every FAQ `id` and normalized `question` unique, with `verification_status` set to `verified` or `unverified`.
5. Run `python -m app.services.knowledge_base` from `backend/` before committing.

---

<p align="center">
  Built for <strong>Abhimo Technologies Private Limited, Mangaluru</strong> · Official Contact: <code>support@abhimo.com</code> · <code>+91 78297 38999</code>
</p>
