from app.db.database import AsyncSessionLocal
from app.models.job import Job
from app.services.duplicate import save_embedding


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
        document = f"""
Company: {job.company}
Role: {job.role}
Location: {job.location}
Batch: {job.batch}
Description: {job.description}
"""

        save_embedding(str(job.id), document)
