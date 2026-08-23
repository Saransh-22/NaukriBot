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
    
    import re
    content = re.sub(r'^```json\s*', '', content, flags=re.MULTILINE)
    content = re.sub(r'^```\s*$', '', content, flags=re.MULTILINE)
    content = content.strip()
    
    try:
        return json.loads(content)
    except json.JSONDecodeError as e:
        print(f"JSON Decode Error in resume_match: {e}\nContent: {content}")
        return {"match_score": 0, "reason": "Failed to parse AI response."}