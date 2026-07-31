import os
from pathlib import Path
from dotenv import load_dotenv
from groq import Groq 

load_dotenv()

my_api_key = os.getenv("GROQ_API_KEY")
if not my_api_key:
    raise ValueError("api error")

client = Groq(api_key = my_api_key)

model = "llama-3.3-70b-versatile"
role = "user"

text = "Hello, my name is nakshatra. I have purchased an Iphone. my email is 123@gmail.com, my contact number is 86044"
prompt=f"""
This is the message by the user. Extract personal information.
{text}
"""
message={
    'role' : role,
    'content' : prompt
}

from pydantic import BaseModel
from typing import List, Optional


class JobD(BaseModel):
    role: optional
    issue:str
    email:str

schema = Ticket.model_json_schema()

response_format={
    'type':'json_object'
}
system_prompt=f"""
Extract the user information stricly based on the schema and give a json output .{schema}
"""
message_system={
    'role':'system',
    'content':system_prompt
}

messages=[message_system,message]

response = client.chat.completions.create(model=model,messages=messages,response_format=response_format)
# print(response)

# print("################################")

answer = response.choices[0].message.content
print(answer)