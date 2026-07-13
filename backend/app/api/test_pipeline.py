from fastapi import APIRouter

from app.services.pipeline import process_message

router = APIRouter()


@router.get("/test-pipeline")
async def test_pipeline():

    context = """
📢 Campus Drive – Ivanti (Internship Cum FTE Opportunity) for 2027 Batch

About the Company: Ivanti is a global enterprise IT and security software company.

Website: https://www.ivanti.com

Job Role: Intern AI / ML

Location: Bangalore/Hyderabad

Education: B.E/B.Tech/M.Tech

CGPA: Above 8.5

Batch: 2027

Internship Duration: 12 Months

Stipend: 35000 per month

PPO Salary: 12 LPA

Deadline: 8 July 2026 4 PM

Registration Link:
https://forms.gle/gQDtzAY65uy9fmxk6
"""

    await process_message(context)

    return {
        "status": "Pipeline Executed Successfully"
    }