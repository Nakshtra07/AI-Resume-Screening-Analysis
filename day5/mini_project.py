import os
from pathlib import Path
from dotenv import load_dotenv
from groq import Groq 

from pydantic import BaseModel
from typing import List, Optional

from week1.day5.resume_parser import read_resume

load_dotenv()

my_api_key = os.getenv("GROQ_API_KEY")
if not my_api_key:
    raise ValueError("api error")

client = Groq(api_key = my_api_key)
model = "llama-3.3-70b-versatile"

text = read_resume("resumes/sample_resume.pdf")

if text is None:
    raise ValueError("Resume format is unsupported")

prompt=f"""
Parse the following resume.
Resume : 
{text}
"""
message={
    'role' : "user",
    'content' : prompt
}

# The above part is reading the resume
class JobD(BaseModel):
    role: Optional[str] = None,
    required_skills : Optional[List[str]] = None
    preferred_skills : Optional[List[str]] = None
    minimum_experience_years : Optional[float] = None
    educational_requirements : Optional[str] = None
    responsibilities : Optional[List[str]] = None

schema = JobD.model_json_schema()



class Experience(BaseModel):
    company : Optional[str] = None
    position : Optional[str] = None
    duration : Optional[str] = None
    responsibilities = Optional[List[str]] = None
    
class Resume(BaseModel):
    name : Optional[str] = None
    email : Optional[str] = None
    phone : Optional[str] = None
    skills : Optional[List[str]] = None
    education = Optional[List[str]] = None
    certifications = Optional[List[str]] = None
    projects = Optional[List[str]] = None
    experiences = Optional[List[Experience]] = None

# Resume schema
# This schema is shown to llm so that it knows what to return
    
resume_schema = Resume.model_json_schema()
# creating a new function to match the resume with job description
class Matchresult(BaseModel):
    score : float
    details : dict

match_schema = Matchresult.model_json_schema()

# System prompt: This tells the system how to behave

system_prompt = f"""
You are an experienced HR recruiter.

Compare the given Job Description and Resume.

Return ONLY valid JSON matching this schema.

The JSON should contain:
- score (0-100)
- details:
    - candidate_name
    - matching_skills
    - missing_skills
    - experience_requirement_met (Yes/No)
    - verdict

Do not invent information.

Schema:

{match_schema}
"""
message_system={
    'role':'system',
    'content':system_prompt
}

messages=[message_system,message]

# Telling groq to return json only
response_format={
    'type':'json_object'
}

# Calling the llm

response = client.chat.completions.create(model=model,messages=messages,response_format=response_format)
# print(response)

# print("################################")

answer = response.choices[0].message.content
print(answer)