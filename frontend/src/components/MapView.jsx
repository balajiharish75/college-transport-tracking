import React, { useEffect, useRef } from 'react';
import { MapContainer, TileLayer, Marker, Popup, useMap } from 'react-leaflet';
import L from 'leaflet';
import { useMapEvents } from 'react-leaflet';

// Custom marker icon
const busIcon = new L.Icon({
  iconUrl: 'https://unpkg.com/leaflet@1.9.4/dist/images/marker-icon.png',
  iconSize: [25, 41],
  iconAnchor: [12, 41],
  popupAnchor: [1, -34],
  shadowSize: [41, 41]
});

const MapView = ({ vehicles }) => {
  const mapRef = useRef(null);

  useEffect(() => {
    if (mapRef.current && vehicles.length > 0) {
      // Center map on first vehicle if available
      const firstVehicle = vehicles[0];
      if (firstVehicle.latitude && firstVehicle.longitude) {
        mapRef.current.flyTo([firstVehicle.latitude, firstVehicle.longitude], 13);
      }
    }
  }, [vehicles]);

  return (
    <div className="map-view">
      <MapContainer
        ref={mapRef}
        center={[40.7128, -74.0060]} // Default to NYC coordinates
        zoom={13}
        scrollWheelZoom={true}
        style={{ height: '500px', width: '100%' }}
      >
        {/* Tile layer using OpenStreetMap */}
        <TileLayer
          attribution='&copy; <a href="https://www.openstreetmap.org/copyright">OpenStreetMap</a> contributors'
          url="https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png"
        />
        
        {/* Display vehicles on map */}
        {vehicles.map((vehicle) => (
          <Marker
            key={vehicle.id || vehicle.vehicle_id}
            position={[vehicle.latitude, vehicle.longitude]}
            icon={busIcon}
          >
            <Popup>
              <strong>Vehicle ID:</strong> {vehicle.vehicle_id}<br/>
              <strong>Speed:</strong> {vehicle.speed} km/h<br/>
              <strong>Heading:</strong> {vehicle.heading}°<br/>
              <strong>Route:</strong> {vehicle.route_id || 'N/A'}<br/>
              <strong>Destination:</strong> {vehicle.destination || 'N/A'}<br/>
              <strong>Occupancy:</strong> {vehicle.occupancy} passengers<br/>
              <strong>Last Updated:</strong> {new Date(vehicle.timestamp).toLocaleTimeString()}
            </Popup>
          </Marker>
        ))}
      </MapContainer>
    </div>
  );
};

export default MapView;