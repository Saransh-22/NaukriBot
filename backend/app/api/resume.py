import os
import shutil

from fastapi import APIRouter, File, HTTPException, UploadFile

from app.services.resume_db_service import (
    get_resume,
    save_resume,
)
from app.services.resume_service import extract_resume_text

router = APIRouter(
    prefix="/resume",
    tags=["Resume"],
)

UPLOAD_DIR = "uploads/resumes"
os.makedirs(UPLOAD_DIR, exist_ok=True)


@router.post("/upload")
async def upload_resume(file: UploadFile = File(...)):

    file_path = os.path.join(
        UPLOAD_DIR,
        file.filename,
    )

    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    text = extract_resume_text(file_path)

    resume = await save_resume(
        file.filename,
        text,
    )

    return {
        "success": True,
        "message": "Resume uploaded successfully",
        "resume": {
            "id": str(resume.id),
            "filename": resume.filename,
        },
    }


@router.get("")
async def get_current_resume():

    resume = await get_resume()

    if resume is None:
        raise HTTPException(
            status_code=404,
            detail="No resume uploaded",
        )

    return {
        "success": True,
        "resume": {
            "id": str(resume.id),
            "filename": resume.filename,
            "uploaded_at": resume.uploaded_at,
        },
    }