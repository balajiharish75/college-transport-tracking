import time
import json
import requests
import threading
from geopy.distance import geodesic
from geopy.point import Point
import random

class VTUSimulator:
    def __init__(self, vehicle_id, route_points, update_interval=5):
        """
        Initialize a VTU simulator
        
        Args:
            vehicle_id: Unique identifier for the vehicle
            route_points: List of (lat, lon) tuples defining the route
            update_interval: Seconds between GPS updates
        """
        self.vehicle_id = vehicle_id
        self.route_points = route_points
        self.update_interval = update_interval
        self.current_point_index = 0
        self.progress_along_segment = 0.0
        self.speed = random.uniform(20, 40)  # km/h
        self.heading = 0.0
        self.running = False
        
    def _calculate_next_position(self):
        """Calculate the next GPS position based on current progress"""
        if self.current_point_index >= len(self.route_points) - 1:
            # Loop back to start
            self.current_point_index = 0
            self.progress_along_segment = 0.0
            
        # Get current and next points
        lat1, lon1 = self.route_points[self.current_point_index]
        lat2, lon2 = self.route_points[self.current_point_index + 1]
        
        # Calculate distance to travel in this update
        # Speed in km/h, convert to km per second, then multiply by update interval
        distance_to_travel = (self.speed / 3600) * self.update_interval
        
        # Calculate total distance of current segment
        start_point = Point(lat1, lon1)
        end_point = Point(lat2, lon2)
        total_distance = geodesic(start_point, end_point).kilometers
        
        # Update progress
        self.progress_along_segment += distance_to_travel
        
        # If we've gone past the end of the segment, move to next segment
        if self.progress_along_segment >= total_distance:
            self.progress_along_segment = 0.0
            self.current_point_index += 1
            
            # Calculate new heading
            if self.current_point_index < len(self.route_points) - 1:
                lat1, lon1 = self.route_points[self.current_point_index]
                lat2, lon2 = self.route_points[self.current_point_index + 1]
                # Simple heading calculation (more accurate would use bearing)
                self.heading = self._calculate_bearing(lat1, lon1, lat2, lon2)
            else:
                # Loop back to start
                self.current_point_index = 0
                lat1, lon1 = self.route_points[0]
                lat2, lon2 = self.route_points[1]
                self.heading = self._calculate_bearing(lat1, lon1, lat2, lon2)
        
        # Calculate current position using interpolation
        if self.current_point_index < len(self.route_points) - 1:
            lat1, lon1 = self.route_points[self.current_point_index]
            lat2, lon2 = self.route_points[self.current_point_index + 1]
            
            # Interpolate position
            fraction = self.progress_along_segment / total_distance
            current_lat = lat1 + (lat2 - lat1) * fraction
            current_lon = lon1 + (lon2 - lon1) * fraction
            
            return current_lat, current_lon
        else:
            # Should not happen, but return last point as fallback
            return self.route_points[-1]
    
    def _calculate_bearing(self, lat1, lon1, lat2, lon2):
        """Calculate bearing between two points"""
        import math
        lat1_rad = math.radians(lat1)
        lat2_rad = math.radians(lat2)
        diff_lon_rad = math.radians(lon2 - lon1)
        
        x = math.sin(diff_lon_rad) * math.cos(lat2_rad)
        y = math.cos(lat1_rad) * math.sin(lat2_rad) - math.sin(lat1_rad) * math.cos(lat2_rad) * math.cos(diff_lon_rad)
        
        bearing_rad = math.atan2(x, y)
        bearing_deg = math.degrees(bearing_rad)
        return (bearing_deg + 360) % 360
    
    def _send_telemetry(self, latitude, longitude):
        """Send telemetry data to the backend"""
        telemetry_data = {
            "vehicle_id": self.vehicle_id,
            "latitude": latitude,
            "longitude": longitude,
            "speed": round(self.speed, 1),
            "heading": round(self.heading, 1),
            "route_id": "route_1",  # Simplified for demo
            "destination": "Main Campus",
            "occupancy": random.randint(10, 50)
        }
        
        try:
            response = requests.post(
                "http://localhost:8000/api/vehicles/",
                json=telemetry_data,
                timeout=5
            )
            if response.status_code == 200:
                print(f"[{self.vehicle_id}] Sent telemetry: {latitude:.6f}, {longitude:.6f}")
            else:
                print(f"[{self.vehicle_id}] Failed to send telemetry: {response.status_code}")
        except Exception as e:
            print(f"[{self.vehicle_id}] Error sending telemetry: {e}")
    
    def start(self):
        """Start the VTU simulator"""
        self.running = True
        print(f"Starting VTU simulator for vehicle {self.vehicle_id}")
        
        while self.running:
            latitude, longitude = self._calculate_next_position()
            self._send_telemetry(latitude, longitude)
            time.sleep(self.update_interval)
    
    def stop(self):
        """Stop the VTU simulator"""
        self.running = False
        print(f"Stopping VTU simulator for vehicle {self.vehicle_id}")

def simulate_multiple_vehicles():
    """Simulate multiple vehicles on different routes"""
    # Define some sample routes (simplified for demo)
    routes = {
        "bus_001": [
            (40.7128, -74.0060),  # Start point
            (40.7150, -74.0080),
            (40.7180, -74.0100),
            (40.7200, -74.0120),  # End point
        ],
        "bus_002": [
            (40.7100, -74.0000),
            (40.7120, -74.0020),
            (40.7150, -74.0050),
            (40.7180, -74.0080),
        ],
        "bus_003": [
            (40.7080, -74.0040),
            (40.7100, -74.0060),
            (40.7130, -74.0080),
            (40.7160, -74.0100),
        ]
    }
    
    # Create and start simulators
    simulators = []
    for vehicle_id, route_points in routes.items():
        simulator = VTUSimulator(vehicle_id, route_points, update_interval=3)
        thread = threading.Thread(target=simulator.start)
        thread.daemon = True
        thread.start()
        simulators.append((simulator, thread))
    
    try:
        # Keep the main thread running
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        print("\nShutting down simulators...")
        for simulator, _ in simulators:
            simulator.stop()

if __name__ == "__main__":
    simulate_multiple_vehicles()