from app.services.llm import extract_job
from app.services.job_service import save_job, check_logical_duplicate
from app.services.duplicate import is_duplicate
from app.services.resume_db_service import get_resume
from app.services.resume_match import calculate_resume_match

# Common placement keywords
JOB_KEYWORDS = [
    "hiring", "apply", "ctc", "salary", "stipend", 
    "internship", "lpa", "fresher", "opportunity", 
    "placement", "package", "role", "off-campus", "on-campus"
]

def contains_job_keywords(text: str) -> bool:
    text_lower = text.lower()
    return any(keyword in text_lower for keyword in JOB_KEYWORDS)


async def process_message(context: str):
    # 1. Fast Keyword Filtering
    if not contains_job_keywords(context):
        print("⏭️ Skipped: No job keywords found.")
        return
        
    # 2. Early Duplicate Check on Raw Message
    if is_duplicate(context):
        print("⏭️ Skipped: Duplicate message detected.")
        return

    # 3. LLM Extraction
    try:
        job = await extract_job(context)
    except Exception as e:
        print(f"❌ Extraction failed: {e}")
        return
        
    job["raw_message"] = context

    # Skip non-placement messages based on LLM decision
    if not job.get("is_job", False):
        print("❌ Not a placement opportunity according to LLM. Skipping.")
        return

    # Extra safety check
    company = job.get("company")
    role = job.get("role")
    
    if not company or not role:
        print("❌ Incomplete placement data. Skipping.")
        return
        
    # Layer 3: Logical Database Duplicate Check
    if await check_logical_duplicate(company, role):
        print(f"⏭️ Skipped: Logical duplicate found in DB for {company} - {role}")
        return

    resume = await get_resume()

    if resume:
        try:
            match = await calculate_resume_match(
                resume.extracted_text,
                job,
            )

            job["match_score"] = match.get("match_score", 0)
            job["match_reason"] = match.get("reason", "")
        except Exception as e:
            print(f"⚠️ Resume match failed: {e}")
            job["match_score"] = 0
            job["match_reason"] = ""

    else:
        job["match_score"] = 0
        job["match_reason"] = ""

    await save_job(job)
