from fastapi import APIRouter
from pydantic import BaseModel
from backend.models.classifier import classify_complaint
from backend.models.priority import detect_priority

router = APIRouter()


class ComplaintRequest(BaseModel):
    user_id: int
    complaint_text: str
    language: str
    location: str


@router.post("/submit-complaint")
def submit_complaint(data: ComplaintRequest):
    category = classify_complaint(data.complaint_text)
    priority = detect_priority(data.complaint_text)

    return {
        "ticket_id": "CIV12345",
        "category": category,
        "priority": priority,
        "status": "Submitted",
        "location": data.location,
    }