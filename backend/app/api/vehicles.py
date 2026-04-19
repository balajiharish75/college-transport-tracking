from fastapi import APIRouter, HTTPException
from typing import List, Optional
from app.models import VehicleTelemetry
from pydantic import BaseModel
from datetime import datetime

router = APIRouter()

class TelemetryCreate(BaseModel):
    vehicle_id: str
    latitude: float
    longitude: float
    speed: Optional[float] = None
    heading: Optional[float] = None
    route_id: Optional[str] = None
    destination: Optional[str] = None
    occupancy: Optional[int] = None

class TelemetryResponse(BaseModel):
    id: int
    vehicle_id: str
    timestamp: datetime
    latitude: float
    longitude: float
    speed: Optional[float]
    heading: Optional[float]
    route_id: Optional[str]
    destination: Optional[str]
    occupancy: Optional[int]

@router.post("/", response_model=TelemetryResponse)
def create_telemetry(telemetry: TelemetryCreate):
    # In a real implementation, this would save to database
    # For now, we'll return a mock response
    return TelemetryResponse(
        id=1,
        vehicle_id=telemetry.vehicle_id,
        timestamp=datetime.utcnow(),
        latitude=telemetry.latitude,
        longitude=telemetry.longitude,
        speed=telemetry.speed,
        heading=telemetry.heading,
        route_id=telemetry.route_id,
        destination=telemetry.destination,
        occupancy=telemetry.occupancy
    )

@router.get("/{vehicle_id}", response_model=List[TelemetryResponse])
def get_vehicle_telemetry(vehicle_id: str, limit: int = 100):
    # Mock response
    return [
        TelemetryResponse(
            id=1,
            vehicle_id=vehicle_id,
            timestamp=datetime.utcnow(),
            latitude=40.7128,
            longitude=-74.0060,
            speed=25.0,
            heading=90.0,
            route_id="route_1",
            destination="Main Campus",
            occupancy=30
        )
    ]