from fastapi import APIRouter
from sqlalchemy import select
from app.db.database import AsyncSessionLocal
from app.models.job import Job

router = APIRouter()

@router.get("/jobs")
async def get_jobs():
    async with AsyncSessionLocal() as session:
        result = await session.execute(select(Job))
        jobs = result.scalars().all()

        return [
            {
                "company": job.company,
                "role": job.role,
                "status": job.status,
                "location": job.location,
                "batch": job.batch,
            }
            for job in jobs
        ]