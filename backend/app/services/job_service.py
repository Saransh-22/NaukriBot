from app.db.database import AsyncSessionLocal
from app.models.job import Job
from app.services.duplicate import save_embedding


async def save_job(job_data: dict):
    async with AsyncSessionLocal() as session:

        # Convert list to comma-separated string
        location = job_data.get("location", "")
        if isinstance(location, list):
            location = ", ".join(location)

        # Optional: do the same for other list fields
        branches = job_data.get("branches", "")
        if isinstance(branches, list):
            branches = ", ".join(branches)

        skills = job_data.get("skills", "")
        if isinstance(skills, list):
            skills = ", ".join(skills)

        job = Job(
            company=job_data.get("company", ""),
            role=job_data.get("role", ""),
            job_type=job_data.get("job_type", ""),
            batch=job_data.get("batch", ""),
            location=location,
            salary=job_data.get("salary", ""),
            deadline=job_data.get("deadline", ""),
            apply_link=job_data.get("apply_link", ""),
            description=job_data.get("description", ""),
            raw_message=job_data.get("raw_message", ""),
            source="telegram",
            embedding_id="",
            status="Not Applied",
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

        print(f"✅ Saved Job : {job.company}")