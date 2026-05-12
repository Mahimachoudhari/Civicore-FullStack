from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from backend.routes.complaints import router as complaint_router
from backend.routes.sos import router as sos_router
from backend.routes.dashboard import router as dashboard_router

app = FastAPI(title="Civicore API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(complaint_router, prefix="/api")
app.include_router(sos_router, prefix="/api")
app.include_router(dashboard_router, prefix="/api")


@app.get("/")
def home():
    return {"message": "Civicore backend is running successfully"}