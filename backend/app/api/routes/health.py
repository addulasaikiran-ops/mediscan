from fastapi import APIRouter
router = APIRouter(tags=["health"])

@router.get("/health")
def health():
    return {"status":"ok","service":"medvision-api","mode":"development-scaffold","clinical_validation":"not_validated"}
