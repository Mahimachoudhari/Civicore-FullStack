from fastapi import APIRouter
from pydantic import BaseModel

router = APIRouter()


class SOSRequest(BaseModel):
    user_id: int
    emergency_type: str
    location: str


@router.post("/sos-alert")
def send_sos(data: SOSRequest):
    return {
        "status": "Alert Sent Successfully",
        "emergency_type": data.emergency_type,
        "location": data.location,
    }