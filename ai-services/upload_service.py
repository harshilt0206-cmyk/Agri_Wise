
from pathlib import Path
from uuid import uuid4
import shutil

from fastapi import UploadFile, HTTPException


UPLOAD_FOLDER = Path("uploads")

SOIL_FOLDER = UPLOAD_FOLDER / "soil_reports"
LAND_FOLDER = UPLOAD_FOLDER / "land_photos"

ALLOWED_SOIL_TYPES = {
    "application/pdf",
    "image/jpeg",
    "image/png"
}

ALLOWED_IMAGE_TYPES = {
    "image/jpeg",
    "image/png"
}

MAX_FILE_SIZE = 10 * 1024 * 1024  # 10 MB


def save_upload(file: UploadFile, folder: Path, allowed_types: set):

    if file.content_type not in allowed_types:
        raise HTTPException(
            status_code=400,
            detail=f"Unsupported file type: {file.filename}"
        )

    folder.mkdir(parents=True, exist_ok=True)

    extension = Path(file.filename or "").suffix.lower()

    if file.content_type == "application/pdf":
        valid_extensions = {".pdf"}
    elif file.content_type == "image/jpeg":
        valid_extensions = {".jpg", ".jpeg"}
    else:
        valid_extensions = {".png"}

    if extension not in valid_extensions:
        raise HTTPException(
            status_code=400,
            detail="File extension does not match its content type."
        )

    filename = f"{uuid4().hex}{extension}"
    file_path = folder / filename

    total_size = 0

    try:
        with file_path.open("wb") as buffer:
            while True:
                chunk = file.file.read(1024 * 1024)

                if not chunk:
                    break

                total_size += len(chunk)

                if total_size > MAX_FILE_SIZE:
                    raise HTTPException(
                        status_code=413,
                        detail="File exceeds the 10 MB limit."
                    )

                buffer.write(chunk)

    except Exception:
        file_path.unlink(missing_ok=True)
        raise

    return {
        "filename": filename,
        "size_bytes": total_size,
        "content_type": file.content_type,
        "status": "uploaded"
    }


def save_soil_report(file: UploadFile):

    return save_upload(
        file,
        SOIL_FOLDER,
        ALLOWED_SOIL_TYPES
    )


def save_land_photos(files: list[UploadFile]):

    if len(files) < 2 or len(files) > 3:
        raise HTTPException(
            status_code=400,
            detail="Upload 2 or 3 land photographs."
        )

    saved_files = []

    try:
        for file in files:
            result = save_upload(
                file,
                LAND_FOLDER,
                ALLOWED_IMAGE_TYPES
            )
            saved_files.append(result)

    except Exception:
        for saved_file in saved_files:
            path = LAND_FOLDER / saved_file["filename"]
            path.unlink(missing_ok=True)
        raise

    return saved_files
