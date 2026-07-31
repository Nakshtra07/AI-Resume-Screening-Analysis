import os
import json
from dotenv import load_dotenv
from groq import Groq

from models import MatchResult

load_dotenv()

my_api_key = os.getenv("GROQ_API_KEY")

if not my_api_key:
    raise ValueError("GROQ_API_KEY not found.")

client = Groq(api_key=my_api_key)

model = "llama-3.3-70b-versatile"


def match_resume(job, resume):
    """
    Compare the Job Description and Resume
    and return a MatchResult object.
    """

    # ---------------------------------------------------------
    # Generate the JSON schema for the MatchResult model.
    # ---------------------------------------------------------

    schema = MatchResult.model_json_schema()

    # ---------------------------------------------------------
    # Prompt (no system role needed for this call, per the lecture)
    # ---------------------------------------------------------

    prompt = f"""
You are an experienced HR recruiter.

Compare the candidate's Resume with the Job Description below,
and give a match score.

Job Description:

{job.model_dump_json(indent=2)}

Resume:

{resume.model_dump_json(indent=2)}

Return ONLY valid JSON matching this schema.

Do not invent any information.

The "details" field should contain:
- candidate_name
- matching_skills
- missing_skills
- experience_requirement_met
- verdict (a short, final verdict explaining the score)

Keep the verdict short and to the point.

Schema:

{schema}
"""

    messages = [
        {
            "role": "user",
            "content": prompt
        }
    ]

    # ---------------------------------------------------------
    # Call the LLM.
    # ---------------------------------------------------------

    response = client.chat.completions.create(
        model=model,
        messages=messages,
        response_format={"type": "json_object"}
    )

    # ---------------------------------------------------------
    # Convert JSON string into a Python dictionary.
    # ---------------------------------------------------------

    answer = response.choices[0].message.content

    match_dict = json.loads(answer)

    # ---------------------------------------------------------
    # Convert dictionary into a MatchResult object.
    # ---------------------------------------------------------

    match_result = MatchResult(**match_dict)

    return match_result