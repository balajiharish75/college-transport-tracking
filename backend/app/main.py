from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.api import vehicles

app = FastAPI(title="College Transport Tracking System")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(vehicles.router, prefix="/api/vehicles", tags=["vehicles"])

@app.get("/health")
def health_check():
    return {"status": "healthy"}