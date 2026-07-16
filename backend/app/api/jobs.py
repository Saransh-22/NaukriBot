from fastapi import APIRouter
from sqlalchemy import select
from app.db.database import AsyncSessionLocal
from app.models.job import Job

router = APIRouter()

@router.get("/jobs")
async def get_jobs():
    async with AsyncSessionLocal() as session:
        result = await session.execute(
            select(Job).order_by(Job.created_at.desc())
        )
        jobs = result.scalars().all()
        return [
            {
                "id": str(job.id),
                "company": job.company,
                "role": job.role,
                "job_type": job.job_type,
                "location": job.location,
                "batch": job.batch,
                "internship_duration": job.internship_duration,
                "internship_stipend": job.internship_stipend,
                "fte_salary": job.fte_salary,
                "degrees": job.degrees,
                "branches": job.branches,
                "cgpa": job.cgpa,
                "skills": job.skills,
                "selection_process": job.selection_process,
                "deadline": job.deadline,
                "apply_link": job.apply_link,
                "website": job.website,
                "company_type": job.company_type,
                "description": job.description,
                "status": job.status,
                "created_at": job.created_at.isoformat() if job.created_at else None,
                "match_score": job.match_score,
                "match_reason": job.match_reason,
            }
            for job in jobs
        ]