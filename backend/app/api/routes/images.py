import hashlib
import io
import uuid
import warnings
from pathlib import Path, PureWindowsPath

from fastapi import APIRouter, File, HTTPException, UploadFile
from PIL import Image, ImageOps, UnidentifiedImageError

from app.core.config import settings

router = APIRouter(prefix="/images", tags=["images"])

FORMAT_MIME_TYPES = {
    "JPEG": "image/jpeg",
    "PNG": "image/png",
    "WEBP": "image/webp",
}
FORMAT_EXTENSIONS = {"JPEG": ".jpg", "PNG": ".png", "WEBP": ".webp"}


def inspect_image(content: bytes, filename: str | None) -> dict:
    """Validate image bytes and return metadata without persisting or inferring."""
    if not content:
        raise HTTPException(status_code=400, detail="The uploaded file is empty.")

    max_bytes = settings.max_upload_size_mb * 1024 * 1024
    if len(content) > max_bytes:
        raise HTTPException(status_code=413, detail="The uploaded file exceeds the configured size limit.")

    try:
        with warnings.catch_warnings():
            warnings.simplefilter("error", Image.DecompressionBombWarning)
            with Image.open(io.BytesIO(content)) as image:
                image.verify()
            with Image.open(io.BytesIO(content)) as image:
                image_format = image.format
                width, height = image.size
                if getattr(image, "n_frames", 1) != 1:
                    raise HTTPException(status_code=415, detail="Animated or multi-frame images are not supported.")
    except (UnidentifiedImageError, OSError, Image.DecompressionBombError, Image.DecompressionBombWarning):
        raise HTTPException(status_code=415, detail="The file is not a supported, readable image.")

    if image_format not in FORMAT_MIME_TYPES:
        raise HTTPException(status_code=415, detail="Only JPEG, PNG, and WEBP are supported.")
    if width < 32 or height < 32 or width > 10000 or height > 10000:
        raise HTTPException(status_code=422, detail="Image dimensions are outside the accepted range.")

    safe_name = (filename or "upload").replace("\\\\", "/").split("/")[-1]
    safe_name = PureWindowsPath(safe_name).name or Path("upload").name
    return {
        "filename": safe_name[:255],
        "format": image_format,
        "mime_type": FORMAT_MIME_TYPES[image_format],
        "extension": FORMAT_EXTENSIONS[image_format],
        "width": width,
        "height": height,
        "size_bytes": len(content),
        "sha256": hashlib.sha256(content).hexdigest(),
    }


@router.post("/validate")
async def validate_image(file: UploadFile = File(...)):
    """Validate an image in memory only. No persistence or inference occurs."""
    content = await file.read(settings.max_upload_size_mb * 1024 * 1024 + 1)
    metadata = inspect_image(content, file.filename)
    return {
        "validation_id": str(uuid.uuid4()),
        **{key: value for key, value in metadata.items() if key not in {"mime_type", "extension"}},
        "persisted": False,
        "notice": "Validation only. No image was stored and no model inference was performed.",
    }
