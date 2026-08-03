# NaukriBot

NaukriBot is a full-stack placement tracker that listens to Telegram placement groups, extracts internship and full-time opportunities with AI, stores them in PostgreSQL, deduplicates them with ChromaDB, and surfaces everything in a React dashboard.

## What it does

- Listens to a Telegram placement group and processes new messages automatically.
- Uses Groq-hosted Llama 3.3 to extract structured job details from chat messages.
- Filters out non-job messages and duplicate opportunities.
- Stores jobs in PostgreSQL through an async FastAPI backend.
- Supports PDF resume upload and AI-based job matching.
- Shows jobs, status, and match information in a Vite + React dashboard.

## Tech Stack

- FastAPI
- PostgreSQL
- SQLAlchemy 2
- Telethon
- Groq
- ChromaDB
- Sentence Transformers
- PyMuPDF
- React 19
- Vite
- React Query
- Tailwind CSS 4

## Project Structure

- `backend/` - FastAPI app, Telegram listener, database code, and AI services.
- `frontend/` - React dashboard for jobs and resume management.
- `chroma_db/` - Persistent ChromaDB storage.
- `uploads/` - Uploaded resumes.
- `downloads/` - Local download workspace used by backend services.
- `backend/naukribot_session.session` - Telethon session file.

## Backend Features

- Telegram listener starts automatically when the FastAPI app starts.
- Job extraction pipeline parses company, role, location, batch, salary, skills, deadline, and related metadata.
- Duplicate detection prevents saving the same opportunity more than once.
- Resume matching calculates a match score and reason when a resume is available.
- REST endpoints expose jobs, resume upload, and job status updates.

## Frontend Features

- Dashboard with job counts, applied/interview stats, and average match score.
- Jobs page for browsing the full placement feed.
- Resume page for uploading and replacing a PDF resume.
- Responsive Vite app powered by React Query.

## Environment Variables

Create a `backend/.env` file with at least the following values:

```env
DATABASE_URL=postgresql+asyncpg://postgres:YOUR_DB_PASSWORD@localhost:5432/naukribot
GROQ_API_KEY=your_groq_api_key
LLM_MODEL=llama-3.3-70b-versatile
TELEGRAM_API_ID=your_telegram_api_id
TELEGRAM_API_HASH=your_telegram_api_hash
TELEGRAM_PHONE=your_phone_number
```

For the frontend, set the API base URL:

```env
VITE_API_URL=http://localhost:8000
```

## Local Development

### 1. Start PostgreSQL

You can run PostgreSQL with Docker using `backend/docker-compose.yml`:

```bash
cd backend
docker compose up -d postgres
```

### 2. Run the backend

```bash
cd backend
python -m venv .venv
.venv\\Scripts\\activate
pip install -r requirements.txt
uvicorn app.main:app --reload --port 8000
```

### 3. Run the frontend

```bash
cd frontend
npm install
npm run dev
```

The frontend runs on `http://localhost:5173` and the backend runs on `http://localhost:8000`.

## Docker Compose

The backend folder also includes a full compose setup for PostgreSQL and the API service:

```bash
cd backend
docker compose up --build
```

## API Endpoints

- `GET /` - Health check.
- `GET /jobs` - Fetch all saved jobs.
- `PATCH /jobs/{job_id}/status` - Update a job status.
- `GET /resume` - Get the currently uploaded resume.
- `POST /resume/upload` - Upload a PDF resume.

## Current Status

The core product is complete as a working full-stack MVP.

## Notes

- The backend expects a valid PostgreSQL database and Telegram credentials before it can ingest placement messages.
- Resume uploads accept PDF files.
- The Telegram listener is tied to the configured placement group ID in the backend service layer.