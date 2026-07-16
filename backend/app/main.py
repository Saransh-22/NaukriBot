import asyncio
from contextlib import asynccontextmanager
from fastapi import FastAPI
from app.core.config import settings
from app.db.init_db import init_db
from app.services.start_telegram import start_telegram
from app.api.jobs import router as jobs_router
from fastapi.middleware.cors import CORSMiddleware
from app.api.resume import router as resume_router
from app.api.job_status import router as status_router


@asynccontextmanager
async def lifespan(app: FastAPI):
    await init_db()
    asyncio.create_task(start_telegram())
    yield

app = FastAPI(
    title=settings.APP_NAME,
    version=settings.APP_VERSION,
    lifespan=lifespan,
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "https://naukribot.saransh.live",
        "https://saransh.live",
        "https://www.saransh.live",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
async def home():
    return {
        "status": "running",
        "application": settings.APP_NAME,
    }

app.include_router(jobs_router)
app.include_router(resume_router)
app.include_router(status_router)