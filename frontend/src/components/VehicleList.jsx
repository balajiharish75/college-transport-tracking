import React from 'react';

const VehicleList = ({ vehicles }) => {
  return (
    <div className="vehicle-list">
      <h2>Active Vehicles ({vehicles.length})</h2>
      {vehicles.length === 0 ? (
        <p>No vehicles currently tracking</p>
      ) : (
        <ul>
          {vehicles.map((vehicle) => (
            <li key={vehicle.id || vehicle.vehicle_id} className="vehicle-item">
              <div className="vehicle-info">
                <strong>Vehicle ID:</strong> {vehicle.vehicle_id}
              </div>
              <div className="vehicle-details">
                <span>Speed: {vehicle.speed} km/h</span>
                <span>Heading: {vehicle.heading}°</span>
                <span>Route: {vehicle.route_id || 'N/A'}</span>
                <span>Destination: {vehicle.destination || 'N/A'}</span>
                <span>Occupancy: {vehicle.occupancy} passengers</span>
                <span>Last Updated: {new Date(vehicle.timestamp).toLocaleTimeString()}</span>
              </div>
            </li>
          ))}
        </ul>
      )}
    </div>
  );
};

export default VehicleList;