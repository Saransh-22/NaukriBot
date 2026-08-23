from sqlalchemy import select
from datetime import datetime, timedelta, timezone
from app.db.database import AsyncSessionLocal
from app.models.job import Job
from app.services.duplicate import save_embedding


async def check_logical_duplicate(company: str, role: str) -> bool:
    if not company or not role:
        return False
    
    # Normalize for comparison
    comp_norm = company.strip().lower()
    role_norm = role.strip().lower()
    
    async with AsyncSessionLocal() as session:
        # Check if same company and role posted in last 14 days
        # Using simple python filtering for normalized comparison if direct SQL isn't indexing well, 
        # but for simplicity we will do a direct SQL query first.
        cutoff_date = datetime.now(timezone.utc) - timedelta(days=14)
        
        stmt = select(Job).where(
            Job.created_at >= cutoff_date
        )
        result = await session.execute(stmt)
        recent_jobs = result.scalars().all()
        
        for j in recent_jobs:
            if j.company.strip().lower() == comp_norm and j.role.strip().lower() == role_norm:
                return True
                
        return False


async def save_job(job_data: dict):
    async with AsyncSessionLocal() as session:
        def to_text(value):
            if isinstance(value, list):
                return ", ".join(str(v) for v in value)
            return value or ""

        job = Job(
            company=job_data.get("company", ""),
            role=job_data.get("role", ""),
            job_type=job_data.get("job_type", ""),
            batch=job_data.get("batch", ""),

            location=to_text(job_data.get("location")),
            salary=job_data.get("salary", ""),
            deadline=job_data.get("deadline", ""),

            apply_link=job_data.get("apply_link", ""),
            description=job_data.get("description", ""),
            raw_message=job_data.get("raw_message", ""),

            source=job_data.get("source", "telegram"),
            embedding_id="",
            status="Not Applied",

            internship_duration=job_data.get("internship_duration", ""),
            internship_stipend=job_data.get("internship_stipend", ""),
            fte_salary=job_data.get("fte_salary", ""),

            degrees=to_text(job_data.get("degrees")),
            branches=to_text(job_data.get("branches")),
            cgpa=job_data.get("cgpa", ""),

            skills=to_text(job_data.get("skills")),

            selection_process=to_text(job_data.get("selection_process")),

            website=job_data.get("website", ""),
            company_type=job_data.get("company_type", ""),
            match_score=job_data.get("match_score", 0),
            match_reason=job_data.get("match_reason", ""),
        )

        session.add(job)
        await session.commit()
        await session.refresh(job)
        # Save the raw message to ChromaDB for accurate pre-extraction duplicate detection
        save_embedding(str(job.id), job.raw_message)
