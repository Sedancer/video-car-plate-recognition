export interface Vehicle {
  id: number;
  license_plate: string;
  brand?: string | null;
  model?: string | null;
  color?: string | null;
}

export interface Observation {
  id: number;
  vehicle: Vehicle;
  timestamp: string;
  latitude: number;
  longitude: number;
}
