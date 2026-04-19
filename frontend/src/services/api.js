import axios from 'axios';

const API_URL = '/api';

export const api = {
  getVehicles: () => axios.get(`${API_URL}/vehicles/`),
  getVehicleById: (vehicleId) => axios.get(`${API_URL}/vehicles/${vehicleId}`),
  // Additional API methods can be added here
};