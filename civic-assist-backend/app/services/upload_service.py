import os
import uuid

from fastapi import UploadFile
from app.config import settings


ALLOWED_IMAGE_EXTENSIONS = [
    ".jpg",
    ".jpeg",
    ".png",
]


async def save_image(
    file: UploadFile,
) -> dict[str, str]:
    """
    Save an uploaded image and return its metadata.
    """

    if file.filename is None:
        raise ValueError("Invalid file.")

    extension = os.path.splitext(
        file.filename
    )[1].lower()

    if extension not in ALLOWED_IMAGE_EXTENSIONS:
        raise ValueError(
            "Only JPG, JPEG and PNG images are allowed."
        )

    os.makedirs(
        settings.UPLOAD_FOLDER,
        exist_ok=True,
    )

    unique_filename = (
        f"{uuid.uuid4()}{extension}"
    )

    file_path = os.path.join(
        settings.UPLOAD_FOLDER,
        unique_filename,
    )

    contents = await file.read()

    with open(
        file_path,
        "wb",
    ) as image:

        image.write(contents)

    return {
        "file_name": unique_filename,
        "file_path": file_path,
    }