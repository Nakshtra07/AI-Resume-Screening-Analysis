import os
import json
from dotenv import load_dotenv
from groq import Groq

from models import Resume


# Load the API key from the .env file.

load_dotenv()

my_api_key = os.getenv("GROQ_API_KEY")

if not my_api_key:
    raise ValueError("API Key kaha h bhai.")

client = Groq(api_key=my_api_key)

model = "llama-3.3-70b-versatile"


def parse_resume(resume_text):
    """
    Parse the extracted resume text into a Resume object.
    """
    
    # Generate the JSON schema for the Resume model.

    schema = Resume.model_json_schema()

    # User Prompt

    prompt = f"""
Parse the following resume.

Resume:

{resume_text}
"""

    # ---------------------------------------------------------
    # System Prompt
    # ---------------------------------------------------------

    system_prompt = f"""
You are an expert resume parser.

Different resumes use different headings.

Treat headings like:
- Experience
- Work History
- Employment
- Internship

as the same section.

Return ONLY valid JSON matching the following schema.
Do not return the schema itself.

Do not return unnecessary fields like "properties", "title", or "type".

Do not invent any information.

If some information is missing,
return null or an empty list.

Schema:

{schema}
"""

    messages = [
        {
            "role": "system",
            "content": system_prompt
        },
        {
            "role": "user",
            "content": prompt
        }
    ]

    # Call the LLM.

    response = client.chat.completions.create(
        model=model,
        messages=messages,
        response_format={"type": "json_object"}
    )

    # ---------------------------------------------------------
    # Convert JSON string into a Python dictionary.
    # ---------------------------------------------------------

    answer = response.choices[0].message.content
    print("========== RAW LLM RESPONSE ==========")
    print(answer)
    print("======================================")

    resume_dict = json.loads(answer)

    # ---------------------------------------------------------
    # Convert dictionary into a Resume object.
    # ---------------------------------------------------------

    resume = Resume(**resume_dict)

    return resume