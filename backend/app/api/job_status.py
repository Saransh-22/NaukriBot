from uuid import UUID
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from sqlalchemy import select
from app.db.database import AsyncSessionLocal
from app.models.job import Job

router = APIRouter()

class StatusUpdate(BaseModel):
    status: str

@router.patch("/jobs/{job_id}/status")
async def update_job_status(
    job_id: UUID,
    body: StatusUpdate,
):
    async with AsyncSessionLocal() as session:
        result = await session.execute(
            select(Job).where(Job.id == job_id)
        )
        job = result.scalar_one_or_none()
        if job is None:
            raise HTTPException(
                status_code=404,
                detail="Job not found",
            )
        job.status = body.status
        await session.commit()
        return {
            "message": "Status Updated Successfully"
        }