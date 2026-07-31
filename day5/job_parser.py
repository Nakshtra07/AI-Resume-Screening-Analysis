import os
import json
from dotenv import load_dotenv
from groq import Groq

from models import JobD


# Load the API key from the .env file.
load_dotenv()

my_api_key = os.getenv("GROQ_API_KEY")

if not my_api_key:
    raise ValueError("GROQ_API_KEY not found.")

client = Groq(api_key=my_api_key)
model = "llama-3.3-70b-versatile"


def parse_job(job_description):
    """
    Parse a Job Description into a JobD object.
    """
    # Generate the JSON schema for the JobD model.

    schema = JobD.model_json_schema()

    # ---------------------------------------------------------
    # User Prompt
    # ---------------------------------------------------------

    prompt = f"""
Parse the following Job Description.

Job Description:

{job_description}
"""

    # ---------------------------------------------------------
    # System Prompt
    # ---------------------------------------------------------

    system_prompt = f"""
You are an expert HR recruiter.

Extract the information from the given Job Description.

Return ONLY valid JSON matching this schema.

Do not return the schema itself.

Do not return unnecessary fields like "properties", "title", or "type".

Do not invent any information.

If some information is missing,
return null or an empty list.

Schema:

{schema}
"""

    messages = [
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": prompt},
    ]

    # ---------------------------------------------------------
    # Call the LLM.
    # ---------------------------------------------------------

    response = client.chat.completions.create(
        model=model, messages=messages, response_format={"type": "json_object"}
    )

    # ---------------------------------------------------------
    # Convert JSON string into a Python dictionary.
    # ---------------------------------------------------------

    answer = response.choices[0].message.content

    job_dict = json.loads(answer)

    # ---------------------------------------------------------
    # Convert dictionary into a JobD object.
    # ---------------------------------------------------------

    job = JobD(**job_dict)

    return job
