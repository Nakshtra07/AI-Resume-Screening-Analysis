import time
from pathlib import Path
 
from resume_reader import read_resume
from resume_parser import parse_resume
from job_parser import parse_job
from matcher import match_resume


def main():

    # Sample Job Description
    # Later this can be read from a file or user input.

    job_description = """
    Software Engineer

    Required Skills:
    - Python
    - SQL
    - FastAPI
    - Git

    Preferred Skills:
    - Docker
    - AWS

    Minimum Experience:
    2 years

    Education:
    Bachelor's Degree in Computer Science or related field.
    """
    # Parse the Job Description.

    job = parse_job(job_description)
    
     # Process every resume in the resumes/ folder.
    # ---------------------------------------------------------
 
    resume_folder = Path("resumes")
    all_results = []
 
    for file_path in resume_folder.iterdir():
 
        if file_path.suffix.lower() not in (".pdf", ".docx"):
            continue
 
        print(f"Processing: {file_path.name}")
 
        resume_text = read_resume(str(file_path))
        resume = parse_resume(resume_text)
        time.sleep(5)  # avoid hitting the LLM rate limit
 
        match_result = match_resume(job, resume)
        time.sleep(5)  # avoid hitting the LLM rate limit
 
        print(f"Score: {match_result.score}")
 
        all_results.append({
            "name": resume.name,
            "score": match_result.score,
            "details": match_result.details,
        })
 
    # ---------------------------------------------------------
    # Rank candidates by score, highest first.
    # ---------------------------------------------------------
 
    all_results.sort(key=lambda r: r["score"], reverse=True)
 
    def print_candidate(result):
        print(f"\n{result['name']} - Score: {result['score']}")
        for key, value in result["details"].items():
            print(f"{key}: {value}")
 
    print("\n==============================")
    print("Top 2 Candidates")
    print("==============================")
 
    for result in all_results[:2]:
        print_candidate(result)
 
    print("\n==============================")
    print("Bottom 2 Candidates")
    print("==============================")
 
    for result in all_results[-2:]:
        print_candidate(result)
 
 
if __name__ == "__main__":
    main()