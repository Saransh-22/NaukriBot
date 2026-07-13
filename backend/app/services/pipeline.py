import json
import traceback

from app.services.llm import extract_job
from app.services.job_service import save_job
from app.services.duplicate import is_duplicate


async def process_message(context: str):

    try:
        print("🚀 Pipeline Started")

        job = await extract_job(context)
        print("✅ LLM Finished")

        job["raw_message"] = context

        document = f"""
Company: {job.get("company", "")}
Role: {job.get("role", "")}
Location: {job.get("location", "")}
Batch: {job.get("batch", "")}
Description: {job.get("description", "")}
"""

        print("✅ Document Created")

        if is_duplicate(document):
            print("⚠️ Duplicate Job")
            return

        print("✅ Duplicate Check Passed")

        print(json.dumps(job, indent=4))

        await save_job(job)

        print("✅ Saved Successfully")

    except Exception:
        traceback.print_exc()