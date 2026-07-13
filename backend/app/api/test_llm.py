from fastapi import APIRouter
from app.services.llm import extract_job

router = APIRouter()

@router.get("/llm-test")
async def llm_test():
    sample = """
    Amazon is hiring SDE Interns
    Batch : 2027
    Location : Bangalore
    CTC : 45 LPA
    Deadline : 30 July
    Apply :
    https://amazon.jobs
    """
    return await extract_job(sample)