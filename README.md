# Week 1: Resume Screening LLM (Day 5)

## Overview

The Day 5 mini-project implements an automated Resume Screening System powered by LLMs (Groq Llama 3.3 70B) and Pydantic structured output parsing. It reads candidate resumes in PDF and DOCX formats, extracts structured profile data, compares them against a job description, and ranks the candidates based on qualification score and match analysis.

## Key Features

- Multiformat Resume Parsing: Reads `.pdf` and `.docx` files from the `resumes/` folder.
- Structured Data Extraction: Uses Pydantic schemas and Groq JSON mode to extract candidate information (skills, experience, education).
- Job Matching & Scoring: Compares candidate profiles against job requirements to calculate match scores (0-100), key strengths, missing skills, and overall verdict.
- Automated Ranking: Sorts processed candidates and outputs the top and bottom performing applicants.

## Codebase Structure (`day5/`)

- `main.py`: Main entry point that iterates over resumes, runs parsing and matching, and prints ranked candidate results.
- `resume_reader.py`: Extracts raw text content from `.pdf` and `.docx` documents.
- `resume_parser.py`: Sends extracted text to LLM to produce structured `Resume` schema objects.
- `job_parser.py`: Parses raw job descriptions into structured `JobD` schema objects.
- `matcher.py`: Prompts the LLM to rate candidate fit against job requirements.
- `models.py`: Pydantic data models for `Resume`, `JobD`, and `MatchResult`.

## Prerequisites

- Python >= 3.14 (or Python 3.10+)
- [uv](https://github.com/astral-sh/uv) (recommended) or standard Python `venv`
- Groq API Key

## Setup and Execution Steps

### 1. Initialize project
```bash
uv init
```

### 2. Navigate into day5
```bash
cd day5
```

### 3. Add dependencies
```bash
uv add groq python-dotenv pypdf python-docx
```

### 4. Create virtual environment
```bash
uv venv python 3.14
```

### 5. Activate virtual environment
On Windows:
```cmd
.venv\Scripts\activate
```
On macOS/Linux:
```bash
source .venv/bin/activate
```

### 6. Configure environment variables
Create a `.env` file in `day5/` and set your Groq API key:
```env
GROQ_API_KEY=your_groq_api_key_here
```

### 7. Run the application
```bash
python main.py
```

