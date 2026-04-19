// Simple vehicle store for state management
// In a more complex app, we might use Redux or Zustand
let vehicles = [];
let listeners = [];

export const vehicleStore = {
  subscribe: (listener) => {
    listeners.push(listener);
    return () => {
      listeners = listeners.filter(l => l !== listener);
    };
  },
  
  setVehicles: (newVehicles) => {
    vehicles = newVehicles;
    listeners.forEach(listener => listener(vehicles));
  },
  
  getVehicles: () => vehicles,
  
  updateVehicle: (updatedVehicle) => {
    const index = vehicles.findIndex(v => v.vehicle_id === updatedVehicle.vehicle_id);
    if (index !== -1) {
      const newVehicles = [...vehicles];
      newVehicles[index] = { ...vehicles[index], ...updatedVehicle };
      vehicles = newVehicles;
      listeners.forEach(listener => listener(vehicles));
    }
  }
};