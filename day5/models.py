from pydantic import BaseModel
from typing import List, Optional


# ---------------------------------------------------------
# Job Description Model
# ---------------------------------------------------------

class JobD(BaseModel):
    role: Optional[str] = None
    required_skills: Optional[List[str]] = None
    preferred_skills: Optional[List[str]] = None
    minimum_experience_years: Optional[float] = None
    educational_requirements: Optional[str] = None
    responsibilities: Optional[List[str]] = None


# ---------------------------------------------------------
# Experience Model
# Stores one work experience from the resume.
# ---------------------------------------------------------

class Experience(BaseModel):
    company: Optional[str] = None
    position: Optional[str] = None
    duration: Optional[str] = None
    responsibilities: Optional[List[str]] = None
    skills_used: Optional[List[str]] = None


# ---------------------------------------------------------
# Resume Model
# ---------------------------------------------------------

class Resume(BaseModel):
    name: Optional[str] = None
    email: Optional[str] = None
    phone: Optional[str] = None
    skills: Optional[List[str]] = None
    education: Optional[List[str]] = None
    certifications: Optional[List[str]] = None
    projects: Optional[List[str]] = None
    experiences: Optional[List[Experience]] = None
    total_experience_years = Optional[float] = None


# ---------------------------------------------------------
# Match Result Model
# Stores the final comparison result between
# the Job Description and the Resume.
# ---------------------------------------------------------

class MatchResult(BaseModel):
    score: float
    details: dict