from fastapi import APIRouter

router = APIRouter()


@router.get("/dashboard-stats")
def dashboard_stats():
    return {
        "total_complaints": 250,
        "resolved": 180,
        "pending": 70,
        "active_sos": 3,
    }