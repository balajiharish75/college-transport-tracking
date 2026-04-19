from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_health_check():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "healthy"}

def test_create_telemetry():
    telemetry_data = {
        "vehicle_id": "bus_001",
        "latitude": 40.7128,
        "longitude": -74.0060,
        "speed": 25.0,
        "heading": 90.0,
        "route_id": "route_1",
        "destination": "Main Campus",
        "occupancy": 30
    }
    response = client.post("/api/vehicles/", json=telemetry_data)
    assert response.status_code == 200
    data = response.json()
    assert data["vehicle_id"] == "bus_001"
    assert data["latitude"] == 40.7128
    assert data["longitude"] == -74.0060
    assert data["speed"] == 25.0
    assert data["heading"] == 90.0
    assert data["route_id"] == "route_1"
    assert data["destination"] == "Main Campus"
    assert data["occupancy"] == 30

def test_get_vehicle_telemetry():
    response = client.get("/api/vehicles/bus_001")
    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, list)
    assert len(data) > 0
    assert data[0]["vehicle_id"] == "bus_001"