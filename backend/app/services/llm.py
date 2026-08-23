import json
import re
from groq import AsyncGroq
from app.core.config import settings

client = AsyncGroq(api_key=settings.GROQ_API_KEY)

SYSTEM_PROMPT = """
You are NaukriBot, an expert recruiter AI.

You are given:
1. A Telegram placement message
2. (Optional) One or more PDF documents

Your task is to extract ALL placement information with high accuracy.

Rules for Extraction:
1. Determine if the message is a genuine placement/hiring/internship opportunity.
2. If genuine, set "is_job" to true and extract EVERY field.
3. If NOT genuine, set "is_job" to false and leave other fields empty.
4. Normalize Company Names: Remove legal suffixes (e.g., "Tata Consultancy Services Ltd" -> "TCS", "Amazon Web Services" -> "Amazon").
5. Normalize Roles: Keep it standard (e.g., "SDE-1", "Software Engineer", "Data Analyst").

Schema to strictly follow:
{
  "is_job": false,
  "company": "",
  "role": "",
  "job_type": "",
  "internship_duration": "",
  "internship_stipend": "",
  "fte_salary": "",
  "location": [],
  "batch": "",
  "degrees": [],
  "branches": [],
  "cgpa": "",
  "backlogs": "",
  "skills": [],
  "selection_process": [],
  "deadline": "",
  "apply_link": "",
  "description": "",
  "website": "",
  "company_type": "",
  "source": "telegram"
}

Never return markdown formatting.
Return ONLY valid JSON. No explanations.
"""

async def extract_job(context: str) -> dict:
    try:
        response = await client.chat.completions.create(
            model=settings.LLM_MODEL,
            temperature=0,
            response_format={"type":"json_object"},
            messages=[
                {"role": "system", "content": SYSTEM_PROMPT},
                {"role": "user", "content": context}
            ]
        )
        
        content = response.choices[0].message.content
        
        # Sanitize potential markdown backticks that models sometimes output despite response_format
        content = re.sub(r'^```json\s*', '', content, flags=re.MULTILINE)
        content = re.sub(r'^```\s*$', '', content, flags=re.MULTILINE)
        content = content.strip()
        
        return json.loads(content)
        
    except json.JSONDecodeError as e:
        print(f"JSON Decode Error in extract_job: {e}\nRaw Content: {content}")
        return {"is_job": False}
    except Exception as e:
        print(f"Groq API Error in extract_job: {e}")
        return {"is_job": False}