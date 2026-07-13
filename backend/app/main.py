import asyncio
from contextlib import asynccontextmanager
from fastapi import FastAPI
from app.core.config import settings
from app.db.init_db import init_db
from app.api.test import router as test_router
from app.services.start_telegram import start_telegram
from app.api.test_llm import router as llm_router
from app.api.jobs import router as jobs_router
from app.api.test_pipeline import router as test_pipeline_router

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

@app.get("/")
async def home():
    return {
        "status": "running",
        "application": settings.APP_NAME,
    }

app.include_router(test_router)
app.include_router(llm_router)
app.include_router(jobs_router)
app.include_router(test_pipeline_router)