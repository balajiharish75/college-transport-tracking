from app.database import SessionLocal, engine
from app.models import VehicleTelemetry
from sqlalchemy.orm import Session
from sqlalchemy import text
from datetime import datetime

def test_database_connection():
    """Test that we can connect to the database"""
    db = SessionLocal()
    try:
        # Simple query to test connection
        result = db.execute(text("SELECT 1")).fetchone()
        assert result is not None
        assert len(result) > 0
        assert result[0] == 1
    finally:
        db.close()

def test_create_vehicle_telemetry():
    """Test creating a vehicle telemetry record"""
    db = SessionLocal()
    try:
        # Create a new vehicle telemetry record
        telemetry = VehicleTelemetry(
            vehicle_id="bus_001",
            timestamp=datetime.utcnow(),
            latitude=40.7128,
            longitude=-74.0060,
            speed=25.0,
            heading=90.0,
            route_id="route_1",
            destination="Main Campus",
            occupancy=30
        )
        
        db.add(telemetry)
        db.commit()
        db.refresh(telemetry)
        
        # Verify the record was created
        assert telemetry.id is not None
        assert telemetry.vehicle_id == "bus_001"
        assert telemetry.latitude == 40.7128
        assert telemetry.longitude == -74.0060
        assert telemetry.speed == 25.0
        assert telemetry.heading == 90.0
        assert telemetry.route_id == "route_1"
        assert telemetry.destination == "Main Campus"
        assert telemetry.occupancy == 30
        
    finally:
        db.close()

def test_get_vehicle_telemetry():
    """Test retrieving vehicle telemetry records"""
    db = SessionLocal()
    try:
        # Query all vehicle telemetry records
        records = db.query(VehicleTelemetry).all()
        assert len(records) >= 1  # At least the one we created above
        
        # Find our specific record
        found = False
        for r in records:
            if r.vehicle_id == "bus_001":
                found = True
                break
        assert found, "Could not find bus_001 record"
        
    finally:
        db.close()