import hashlib
import io
import uuid
from pathlib import Path
from fastapi import APIRouter, File, HTTPException, UploadFile
from PIL import Image, ImageOps, UnidentifiedImageError
from app.core.config import settings

router = APIRouter(prefix="/images", tags=["images"])
ALLOWED_FORMATS = {"JPEG", "PNG", "WEBP"}

@router.post("/validate")
async def validate_image(file: UploadFile = File(...)):
    """Validate an image in memory only. No persistence or inference occurs."""
    max_bytes = settings.max_upload_size_mb * 1024 * 1024
    content = await file.read(max_bytes + 1)
    if not content:
        raise HTTPException(status_code=400, detail="The uploaded file is empty.")
    if len(content) > max_bytes:
        raise HTTPException(status_code=413, detail="The uploaded file exceeds the configured size limit.")
    try:
        with Image.open(io.BytesIO(content)) as image:
            image.verify()
        with Image.open(io.BytesIO(content)) as image:
            image_format = image.format
            width, height = image.size
            if getattr(image, "n_frames", 1) != 1:
                raise HTTPException(status_code=415, detail="Animated or multi-frame images are not supported.")
    except (UnidentifiedImageError, OSError, Image.DecompressionBombError):
        raise HTTPException(status_code=415, detail="The file is not a supported, readable image.")
    if image_format not in ALLOWED_FORMATS:
        raise HTTPException(status_code=415, detail="Only JPEG, PNG, and WEBP are supported.")
    if width < 32 or height < 32 or width > 10000 or height > 10000:
        raise HTTPException(status_code=422, detail="Image dimensions are outside the accepted range.")
    return {"validation_id":str(uuid.uuid4()),"filename":Path(file.filename or "upload").name,"format":image_format,"width":width,"height":height,"size_bytes":len(content),"sha256":hashlib.sha256(content).hexdigest(),"persisted":False,"notice":"Validation only. No image was stored and no model inference was performed."}
