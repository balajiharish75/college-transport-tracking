import React, { useState, useEffect } from 'react';
import { api } from './services/api';
import MapView from './components/MapView';
import VehicleList from './components/VehicleList';
import NetworkStatus from './components/NetworkStatus';
import { vehicleStore } from './store/vehicleStore';

function App() {
  const [vehicles, setVehicles] = useState([]);
  const [networkStatus, setNetworkStatus] = useState('online');

  useEffect(() => {
    // Subscribe to vehicle store updates
    const unsubscribe = vehicleStore.subscribe(setVehicles);
    
    // Fetch initial vehicle data
    fetchVehicles();
    
    // Set up WebSocket connection for real-time updates
    const ws = new WebSocket('ws://localhost:8000/ws');
    
    ws.onopen = () => {
      setNetworkStatus('online');
      console.log('WebSocket connected');
    };
    
    ws.onmessage = (event) => {
      const data = JSON.parse(event.data);
      // Update vehicle data based on WebSocket message
      vehicleStore.updateVehicle(data);
    };
    
    ws.onclose = () => {
      setNetworkStatus('offline');
      console.log('WebSocket disconnected');
    };
    
    ws.onerror = (error) => {
      setNetworkStatus('error');
      console.error('WebSocket error:', error);
    };
    
    // Cleanup on unmount
    return () => {
      ws.close();
      unsubscribe();
    };
  }, []);

  const fetchVehicles = async () => {
    try {
      const response = await api.getVehicles();
      vehicleStore.setVehicles(response.data);
    } catch (error) {
      console.error('Error fetching vehicles:', error);
      setNetworkStatus('error');
    }
  };

  return (
    <div className="app">
      <header>
        <h1>College Transport Tracking System</h1>
        <NetworkStatus status={networkStatus} />
      </header>
      <main>
        <div className="dashboard">
          <MapView vehicles={vehicles} />
          <VehicleList vehicles={vehicles} />
        </div>
      </main>
    </div>
  );
}

export default App;