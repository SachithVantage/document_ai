from fastapi import APIRouter, UploadFile, File, Depends
from typing import List
from auth import get_current_user
from PyPDF2 import PdfMerger
import os
import shutil

router = APIRouter(prefix="/documents", tags=["Documents"])

UPLOAD_FOLDER = "uploads"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

@router.post("/upload")
def upload_and_merge(
    files: List[UploadFile] = File(...),
    current_user: str = Depends(get_current_user)
):

    saved_files = []

    # Save uploaded files
    for file in files:
        file_path = os.path.join(UPLOAD_FOLDER, file.filename)
        with open(file_path, "wb") as buffer:
            shutil.copyfileobj(file.file, buffer)
        saved_files.append(file_path)

    # Merge PDFs
    merged_filename = f"merged_{current_user.replace('@','_')}.pdf"
    merged_path = os.path.join(UPLOAD_FOLDER, merged_filename)

    merger = PdfMerger()

    for pdf in saved_files:
        merger.append(pdf)

    merger.write(merged_path)
    merger.close()

    return {
        "message": "Files uploaded and merged successfully",
        "merged_file": merged_filename
    }