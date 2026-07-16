import json
from groq import Groq
from app.core.config import settings

client = Groq(api_key=settings.GROQ_API_KEY)

SYSTEM_PROMPT = """
You are NaukriBot.

You are given:

1. Telegram placement message
2. One or more PDF documents

Extract ALL placement information.

If the message is incomplete,
use the PDF.

If both contain information,
prefer the PDF.

Return ONLY JSON.

Schema:

{
"is_job": false,
"company":"",
"role":"",
"job_type":"",
"internship_duration":"",
"internship_stipend":"",
"fte_salary":"",
"location":[],
"batch":"",
"degrees":[],
"branches":[],
"cgpa":"",
"backlogs":"",
"skills":[],
"selection_process":[],
"deadline":"",
"apply_link":"",
"description":"",
"website":"",
"company_type":"",
"source":"telegram"
}

Rules:

1. First determine whether the message is a genuine placement opportunity,
internship opportunity, full-time hiring, hackathon recruitment,
or career opportunity.

2. If it is a placement opportunity:
- Set "is_job" to true.
- Extract every field.

3. If it is NOT a placement opportunity:
- Set "is_job" to false.
- Keep all other fields empty ("", []).

Never return markdown.
Never explain.
Never hallucinate.
Missing fields -> "" or [].
Return ONLY JSON.
"""

async def extract_job(context: str):
    response = client.chat.completions.create(
        model=settings.LLM_MODEL,
        temperature=0,

        response_format={"type":"json_object"},
        messages=[
            {
                "role":"system",
                "content":SYSTEM_PROMPT
            },
            {
                "role":"user",
                "content":context
            }
        ]
    )

    return json.loads(response.choices[0].message.content)