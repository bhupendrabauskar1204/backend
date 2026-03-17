from fastapi import FastAPI, UploadFile, File, Form
from fastapi.responses import FileResponse
import shutil
import os

from resume_parser import extract_resume_text
from skill_extractor import extract_skills
from skill_matcher import find_missing_skills
from resume_generator import generate_updated_resume, save_updated_resume
from course_recommender import recommend_courses

app = FastAPI()

UPLOAD_FOLDER = "uploads"

if not os.path.exists(UPLOAD_FOLDER):
    os.makedirs(UPLOAD_FOLDER)


# -----------------------------
# Resume Match Score Function
# -----------------------------
def calculate_match_score(resume_skills, job_skills):

    if len(job_skills) == 0:
        return 0

    matched = set(resume_skills).intersection(set(job_skills))

    score = (len(matched) / len(job_skills)) * 100

    return round(score, 2)


# -----------------------------
# Home Route
# -----------------------------
@app.get("/")
def home():
    return {"message": "AI Resume Analyzer Running"}


# -----------------------------
# Resume Analyzer API
# -----------------------------
@app.post("/generate_resume/")
async def generate_resume(
    file: UploadFile = File(...),
    job_description: str = Form(...)
):

    try:

        # Save uploaded resume
        file_path = os.path.join(UPLOAD_FOLDER, file.filename)

        with open(file_path, "wb") as buffer:
            shutil.copyfileobj(file.file, buffer)

        # Extract resume text
        resume_text = extract_resume_text(file_path)

        # Extract skills
        resume_skills = extract_skills(resume_text)

        job_skills = extract_skills(job_description)

        # Calculate match score
        match_percentage = calculate_match_score(resume_skills, job_skills)

        # Find missing skills
        missing_skills = find_missing_skills(resume_skills, job_skills)

        # Recommend courses
        courses = recommend_courses(missing_skills)

        # Generate improved resume
        updated_resume = generate_updated_resume(
            resume_text,
            job_description,
            missing_skills
        )

        # Save improved resume
        updated_resume_path = os.path.join(
            UPLOAD_FOLDER,
            "updated_" + file.filename + ".docx"
        )

        save_updated_resume(updated_resume, updated_resume_path)

        # Response
        return {
            "status": "Resume Processed Successfully",
            "resume_skills": resume_skills,
            "job_skills": job_skills,
            "match_percentage": match_percentage,
            "missing_skills": missing_skills,
            "recommended_courses": courses,
            "download_resume": updated_resume_path
        }

    except Exception as e:

        return {"error": str(e)}


# -----------------------------
# Download Resume API
# -----------------------------
@app.get("/download_resume/")
def download_resume(path: str):

    return FileResponse(
        path,
        media_type="application/octet-stream",
        filename="updated_resume.docx"
    )