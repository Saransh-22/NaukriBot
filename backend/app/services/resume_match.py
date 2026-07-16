import json

from groq import AsyncGroq
from app.core.config import settings

client = AsyncGroq(
    api_key=settings.GROQ_API_KEY
)


async def calculate_resume_match(
    resume_text: str,
    job: dict,
):

    prompt = f"""
You are an ATS Resume Matching AI.

Compare the resume with the job.

Resume:
{resume_text}

Job:
{json.dumps(job, indent=2)}

Return ONLY valid JSON.

{{
    "match_score": 92,
    "reason": "Strong Python, FastAPI, ML background. Missing Kubernetes."
}}
"""

    response = await client.chat.completions.create(
        model=settings.LLM_MODEL,
        temperature=0,
        messages=[
            {
                "role": "user",
                "content": prompt,
            }
        ],
    )

    content = response.choices[0].message.content
    content = content.replace("```json", "")
    content = content.replace("```", "")
    content = content.strip()
    return json.loads(content)