from fastapi import APIRouter
from app.core.database import get_recent_scans, get_stats, clear_scans

router = APIRouter()


@router.get("/history")
def scan_history(limit: int = 10):
    scans = get_recent_scans(limit=limit)
    return {"count": len(scans), "scans": scans}


@router.get("/stats")
def scan_stats():
    return get_stats()


@router.delete("/history")
def delete_history():
    clear_scans()
    return {"message": "Scan history cleared successfully"}