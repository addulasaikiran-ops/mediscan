import logging
import uuid
from datetime import datetime, timezone

from fastapi import APIRouter, Depends, File, HTTPException, UploadFile
from postgrest.exceptions import APIError

from app.core.auth import get_current_user
from app.core.config import settings
from app.core.supabase import get_supabase_admin
from app.api.routes.images import inspect_image

logger = logging.getLogger(__name__)
router = APIRouter(tags=["scans"])


def _one(data):
    return data[0] if isinstance(data, list) and data else None


@router.post("/scans", status_code=201)
async def upload_scan(
    file: UploadFile = File(...),
    current_user: dict = Depends(get_current_user),
):
    """Validate, privately store, and register a research image for the caller."""
    content = await file.read(settings.max_upload_size_mb * 1024 * 1024 + 1)
    metadata = inspect_image(content, file.filename)
    user_id = current_user["id"]
    scan_id = str(uuid.uuid4())
    object_path = f"{user_id}/{scan_id}{metadata['extension']}"
    client = get_supabase_admin()
    bucket = client.storage.from_(settings.supabase_storage_bucket)
    uploaded = False
    scan_created = False

    try:
        bucket.upload(
            object_path,
            content,
            file_options={"content-type": metadata["mime_type"], "upsert": "false"},
        )
        uploaded = True

        scan_payload = {
            "id": scan_id,
            "user_id": user_id,
            "bucket_id": settings.supabase_storage_bucket,
            "original_file_path": object_path,
            "original_file_name": metadata["filename"],
            "mime_type": metadata["mime_type"],
            "file_size_bytes": metadata["size_bytes"],
            "image_width": metadata["width"],
            "image_height": metadata["height"],
            "modality": "chest_xray",
            "metadata": {"sha256": metadata["sha256"], "format": metadata["format"]},
        }
        scan_response = client.table("scans").insert(scan_payload).execute()
        scan = _one(scan_response.data)
        if not scan:
            raise RuntimeError("Scan metadata insert returned no row.")
        scan_created = True

        job_response = client.table("analysis_jobs").insert(
            {"scan_id": scan_id, "user_id": user_id, "status": "queued"}
        ).execute()
        job = _one(job_response.data)
        if not job:
            raise RuntimeError("Analysis job insert returned no row.")

        return {
            "scan": scan,
            "analysis_job": job,
            "notice": "Image stored privately. Analysis is queued; no model inference has run yet.",
        }
    except Exception as exc:
        # Best-effort compensation keeps a failed upload from leaving an orphaned object or scan row.
        try:
            if scan_created:
                client.table("scans").delete().eq("id", scan_id).eq("user_id", user_id).execute()
            if uploaded:
                bucket.remove([object_path])
        except Exception:
            logger.exception("Compensation failed for scan %s", scan_id)
        logger.exception("Could not persist uploaded scan")
        if isinstance(exc, HTTPException):
            raise
        if isinstance(exc, APIError):
            raise HTTPException(status_code=502, detail="The scan could not be saved to the research database.") from exc
        raise HTTPException(status_code=502, detail="The image upload could not be completed.") from exc


@router.get("/scans")
def list_scans(current_user: dict = Depends(get_current_user)):
    response = (
        get_supabase_admin()
        .table("scans")
        .select("id,original_file_name,mime_type,file_size_bytes,image_width,image_height,modality,status,created_at,updated_at")
        .eq("user_id", current_user["id"])
        .order("created_at", desc=True)
        .limit(50)
        .execute()
    )
    return {"items": response.data, "limit": 50}


@router.get("/scans/{scan_id}")
def get_scan(scan_id: uuid.UUID, current_user: dict = Depends(get_current_user)):
    client = get_supabase_admin()
    response = (
        client.table("scans")
        .select("*")
        .eq("id", str(scan_id))
        .eq("user_id", current_user["id"])
        .limit(1)
        .execute()
    )
    scan = _one(response.data)
    if not scan:
        raise HTTPException(status_code=404, detail="Scan not found.")
    try:
        signed = client.storage.from_(scan["bucket_id"]).create_signed_url(
            scan["original_file_path"], settings.signed_url_ttl_seconds
        )
        signed_url = signed.get("signedURL") or signed.get("signedUrl")
    except Exception as exc:
        logger.exception("Could not create a signed URL for scan %s", scan_id)
        raise HTTPException(status_code=502, detail="A temporary image URL could not be created.") from exc
    return {
        "scan": scan,
        "signed_image_url": signed_url,
        "signed_url_expires_in": settings.signed_url_ttl_seconds,
    }


@router.get("/analysis-jobs/{job_id}")
def get_analysis_job(job_id: uuid.UUID, current_user: dict = Depends(get_current_user)):
    response = (
        get_supabase_admin()
        .table("analysis_jobs")
        .select("*")
        .eq("id", str(job_id))
        .eq("user_id", current_user["id"])
        .limit(1)
        .execute()
    )
    job = _one(response.data)
    if not job:
        raise HTTPException(status_code=404, detail="Analysis job not found.")
    return {"analysis_job": job}
