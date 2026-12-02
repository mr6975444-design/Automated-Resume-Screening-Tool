
from pathlib import Path
import shutil
import uuid

from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.middleware.cors import CORSMiddleware

from src.extractor import extract_text
from src.cleaner import clean_text
from src.matcher import calculate_similarity, find_matching_skills
from src.ranker import calculate_final_score, rank_candidates


app = FastAPI(
    title="Automated Resume Screening API",
    description="A prototype API for resume and job-description matching",
    version="1.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

UPLOAD_FOLDER = Path("api/uploads")
UPLOAD_FOLDER.mkdir(parents=True, exist_ok=True)

jobs = {}


@app.get("/")
def home():
    return {
        "message": "Automated Resume Screening API is running"
    }


@app.post("/job/create")
def create_job(
    job_description: str,
    required_skills: str
):
    job_id = str(uuid.uuid4())

    jobs[job_id] = {
        "description": clean_text(job_description),
        "skills": [
            skill.strip().lower()
            for skill in required_skills.split(",")
            if skill.strip()
        ],
        "resumes": []
    }

    return {
        "job_id": job_id,
        "message": "Job created successfully"
    }


@app.post("/resume/upload/{job_id}")
async def upload_resume(
    job_id: str,
    file: UploadFile = File(...)
):
    if job_id not in jobs:
        raise HTTPException(
            status_code=404,
            detail="Job not found"
        )

    extension = Path(file.filename).suffix.lower()

    if extension not in [".txt", ".pdf", ".docx"]:
        raise HTTPException(
            status_code=400,
            detail="Only TXT, PDF and DOCX files are supported"
        )

    safe_filename = f"{uuid.uuid4()}{extension}"
    file_path = UPLOAD_FOLDER / safe_filename

    with file_path.open("wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    try:
        resume_text = extract_text(file_path)
    except Exception as error:
        file_path.unlink(missing_ok=True)
        raise HTTPException(
            status_code=400,
            detail=f"Could not read resume: {error}"
        )

    jobs[job_id]["resumes"].append({
        "filename": file.filename,
        "text": clean_text(resume_text)
    })

    return {
        "message": "Resume uploaded successfully",
        "filename": file.filename
    }


@app.get("/rank/{job_id}")
def rank_resumes(job_id: str):
    if job_id not in jobs:
        raise HTTPException(
            status_code=404,
            detail="Job not found"
        )

    job = jobs[job_id]
    candidates = []

    for resume in job["resumes"]:

        similarity = calculate_similarity(
            resume["text"],
            job["description"]
        )

        matching, missing = find_matching_skills(
            resume["text"],
            job["skills"]
        )

        final_score, coverage = calculate_final_score(
            similarity,
            matching,
            job["skills"]
        )

        candidates.append({
            "candidate": resume["filename"],
            "similarity": similarity,
            "skill_coverage": coverage,
            "final_score": final_score,
            "matching_skills": matching,
            "missing_skills": missing
        })

    ranked = rank_candidates(candidates)

    for index, candidate in enumerate(ranked, start=1):
        candidate["rank"] = index

    return {
        "job_id": job_id,
        "candidate_count": len(ranked),
        "results": ranked
    }
