from app.services.llm import extract_job
from app.services.job_service import save_job
from app.services.duplicate import is_duplicate
from app.services.resume_db_service import get_resume
from app.services.resume_match import calculate_resume_match


async def process_message(context: str):
    job = await extract_job(context)
    job["raw_message"] = context

    # Skip non-placement messages
    if not job.get("is_job", False):
        print("❌ Not a placement opportunity. Skipping.")
        return

    # Extra safety check
    if not job.get("company") or not job.get("role"):
        print("❌ Incomplete placement data. Skipping.")
        return

    document = f"""
Company: {job.get("company", "")}
Role: {job.get("role", "")}
Location: {job.get("location", "")}
Batch: {job.get("batch", "")}
Description: {job.get("description", "")}
"""

    if is_duplicate(document):
        return

    resume = await get_resume()

    if resume:
        match = await calculate_resume_match(
            resume.extracted_text,
            job,
        )

        job["match_score"] = match.get("match_score", 0)
        job["match_reason"] = match.get("reason", "")

    else:
        job["match_score"] = 0
        job["match_reason"] = ""

    await save_job(job)
